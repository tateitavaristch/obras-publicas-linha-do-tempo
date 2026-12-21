import json
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from obras_publicas_linha_do_tempo.cli import main
from obras_publicas_linha_do_tempo.engine import (
    analyze_obras, linha_do_tempo, normalize, resumo)
from obras_publicas_linha_do_tempo.report import render_fila, render_obra

REF = date(2026, 12, 21)


def obra(**kw):
    base = {
        "id": "OBRA-TESTE", "nome": "Obra de teste", "orgao_cnpj": "00.000.001/0001-00",
        "executora_cnpj": "00.000.101/0001-00", "municipio": "Município Exemplo",
        "uf": "GO", "status": "em execução", "valor_inicial": 1_000_000,
        "valor_atual": 1_000_000, "valor_repassado": 400_000,
        "valor_executado_financeiro": 400_000, "percentual_fisico": 45,
        "data_inicio": "2026-06-01", "data_prevista_original": "2027-06-01",
        "data_prevista_atual": "2027-06-01",
        "marcos": [{"data": "2026-12-01", "tipo": "medicao",
                    "titulo": "Medição recente", "percentual_fisico": 45}],
    }
    base.update(kw)
    return normalize(base)


def regras(sinais):
    return {s["regra"] for s in sinais}


class TestSinais(unittest.TestCase):
    def test_obra_saudavel_sem_sinal(self):
        self.assertEqual(analyze_obras([obra()], REF), [])

    def test_paralisacao_aparente(self):
        o = obra(marcos=[{"data": "2025-12-01", "tipo": "medicao",
                          "titulo": "Última medição", "percentual_fisico": 45}])
        self.assertIn("paralisacao-aparente", regras(analyze_obras([o], REF)))

    def test_concluida_nao_e_paralisada(self):
        o = obra(status="concluida", percentual_fisico=100,
                 valor_executado_financeiro=1_000_000, valor_repassado=1_000_000,
                 marcos=[{"data": "2024-01-01", "tipo": "medicao", "titulo": "x"}])
        self.assertNotIn("paralisacao-aparente", regras(analyze_obras([o], REF)))

    def test_atraso_prazo_vencido(self):
        o = obra(data_prevista_atual="2026-06-01")
        self.assertIn("atraso-cronograma", regras(analyze_obras([o], REF)))

    def test_atraso_ritmo(self):
        o = obra(data_inicio="2025-07-01", percentual_fisico=20,
                 valor_executado_financeiro=200_000)
        self.assertIn("atraso-cronograma", regras(analyze_obras([o], REF)))

    def test_aditivos_prazo_e_valor(self):
        o = obra(marcos=[
            {"data": "2026-12-01", "tipo": "medicao", "titulo": "Medição"},
            {"data": "2026-09-01", "tipo": "aditivo", "titulo": "Aditivo 1",
             "dias_aditivo": 200, "valor": 300_000}])
        r = regras(analyze_obras([o], REF))
        self.assertIn("aditivo-prazo-relevante", r)
        self.assertIn("aditivo-valor-relevante", r)

    def test_aditivo_pequeno_sem_sinal(self):
        o = obra(marcos=[
            {"data": "2026-12-01", "tipo": "medicao", "titulo": "Medição"},
            {"data": "2026-09-01", "tipo": "aditivo", "titulo": "Aditivo curto",
             "dias_aditivo": 30, "valor": 50_000}])
        r = regras(analyze_obras([o], REF))
        self.assertNotIn("aditivo-prazo-relevante", r)
        self.assertNotIn("aditivo-valor-relevante", r)

    def test_financeiro_descolado(self):
        o = obra(valor_executado_financeiro=800_000)
        self.assertIn("financeiro-descolado-do-fisico",
                      regras(analyze_obras([o], REF)))

    def test_repasse_alto_execucao_baixa(self):
        o = obra(valor_repassado=900_000, percentual_fisico=30,
                 valor_executado_financeiro=250_000)
        self.assertIn("repasse-alto-execucao-baixa",
                      regras(analyze_obras([o], REF)))

    def test_qualidade_do_registro(self):
        o = normalize({"id": "X", "nome": "Sem campos"})
        sinais = analyze_obras([o], REF)
        self.assertIn("qualidade-do-registro", regras(sinais))
        self.assertIn("CNPJ da executora", sinais[0]["evidencia"])

    def test_todo_sinal_tem_explicacoes_legitimas(self):
        o = obra(data_prevista_atual="2026-01-01", valor_repassado=950_000,
                 percentual_fisico=10, valor_executado_financeiro=900_000,
                 marcos=[{"data": "2025-01-01", "tipo": "medicao", "titulo": "x"}])
        sinais = analyze_obras([o], REF)
        self.assertGreaterEqual(len(sinais), 4)
        for s in sinais:
            self.assertTrue(s["explicacoes_legitimas"])
            self.assertTrue(s["fundamento"])


class TestNormalizacaoELinhaDoTempo(unittest.TestCase):
    def test_descarta_dado_pessoal_e_fora_do_esquema(self):
        o = normalize({"idObra": "1", "nomeObra": "Escola", "cpfResponsavel": "000",
                       "nomeFiscal": "Pessoa", "valorPactuado": "1.500.000,00",
                       "percentualExecucaoFisica": 10})
        self.assertEqual(o["id"], "1")
        self.assertEqual(o["valor_inicial"], 1_500_000.0)
        self.assertNotIn("cpfResponsavel", o)
        self.assertNotIn("nomeFiscal", o)

    def test_data_invalida_vira_none(self):
        self.assertIsNone(normalize({"dataInicio": "não é data"})["data_inicio"])

    def test_linha_do_tempo_ordenada_com_estruturais(self):
        o = obra(data_pactuacao="2026-03-01")
        eventos = linha_do_tempo(o)
        datas = [e["data"] for e in eventos]
        self.assertEqual(datas, sorted(datas))
        self.assertEqual(eventos[0]["tipo"], "pactuacao")
        self.assertIn("previsao", {e["tipo"] for e in eventos})


class TestSnapshotECLI(unittest.TestCase):
    def setUp(self):
        caminho = Path(__file__).parent.parent / "examples" / \
            "snapshot-sintetico-2026-12-21.json"
        self.caminho = str(caminho)
        snap = json.loads(caminho.read_text(encoding="utf-8"))
        self.obras = [normalize(o) for o in snap["obras"]]

    def test_snapshot_sintetico_contagens(self):
        sinais = analyze_obras(self.obras, REF)
        r = resumo(self.obras, sinais)
        self.assertEqual(r["total_obras"], 6)
        self.assertEqual(r["total_sinais"], 10)
        self.assertEqual(r["obras_com_sinal"], 4)

    def test_relatorios_trazem_aviso_e_evidencia(self):
        sinais = analyze_obras(self.obras, REF)
        fila = render_fila(self.obras, sinais, "meta de teste")
        self.assertIn("Sinal não é acusação", fila)
        self.assertIn("Explicações legítimas possíveis", fila)
        pagina = render_obra(self.obras[0], sinais[:1])
        self.assertIn("Linha do tempo", pagina)
        self.assertIn("Aditivo 1", pagina)

    def test_cli_analisar_e_obra(self):
        self.assertEqual(main(["analisar", self.caminho, "--formato", "json"]), 0)
        self.assertEqual(main(["analisar", self.caminho, "--uf", "GO"]), 0)
        self.assertEqual(main(["obra", self.caminho, "--id", "OBRA-SINT-001"]), 0)
        self.assertEqual(main(["obra", self.caminho, "--id", "INEXISTENTE"]), 2)


if __name__ == "__main__":
    unittest.main()

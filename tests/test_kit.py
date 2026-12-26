import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import calibrar  # noqa: E402


class Calibrar(unittest.TestCase):
    def setUp(self):
        self.linhas = calibrar.ler(RAIZ / "kit" / "notas-exemplo.csv")

    def test_reserva_nao_entra_no_pedido(self):
        _, reserva = calibrar.separar(self.linhas)
        treino, _ = calibrar.separar(self.linhas)
        pedido = calibrar.pedido_de_ajuste(treino, "claro")
        self.assertEqual(len(reserva), 3)
        for x in reserva:
            self.assertNotIn(x["item"] + ":", pedido)

    def test_medir(self):
        m = calibrar.medir([{"sua": 5, "ia": 6}, {"sua": 5, "ia": 9}])
        self.assertEqual((m["perto"], m["vies"]), (1, 2.5))

    def test_poucos_itens_e_nota_invalida(self):
        for corpo in ("a,1,1,\n", "a,11,1,\n" * 6, "a,x,1,\n" * 6):
            with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
                f.write("item,sua_nota,nota_ia,motivo\n" + corpo)
            with self.assertRaises(ValueError):
                calibrar.ler(f.name)

    def test_comando(self):
        r = subprocess.run([sys.executable, str(RAIZ / "kit" / "calibrar.py"),
                            str(RAIZ / "kit" / "notas-exemplo.csv")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("reservados para teste", r.stdout)


class Praticar(unittest.TestCase):
    def test_tres_idiomas_com_as_mesmas_chaves(self):
        def forma(v):
            if isinstance(v, dict):
                return {k: forma(x) for k, x in v.items()}
            if isinstance(v, list):
                return [forma(x) for x in v]
            return "t"

        textos = {l: json.loads((RAIZ / "praticar" / f"textos.{l}.json").read_text()) for l in ("pt", "en", "es")}
        self.assertEqual(forma(textos["pt"]), forma(textos["en"]))
        self.assertEqual(forma(textos["pt"]), forma(textos["es"]))
        for t in textos.values():
            for ex in t["exercicios"]:
                for campo in ex["campos"]:
                    self.assertIn("{" + campo["id"] + "}", ex["modelo"])

    def test_pagina_esta_montada_com_os_textos_atuais(self):
        r = subprocess.run([sys.executable, str(RAIZ / "praticar" / "montar.py"), "--conferir"])
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()

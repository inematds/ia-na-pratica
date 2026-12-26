#!/usr/bin/env python3
"""Monta praticar/index.html (arquivo único, abre offline) a partir de modelo.html e textos.<idioma>.json.
--conferir só verifica se o index.html está em dia."""
import json
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
dados = {l: json.loads((AQUI / f"textos.{l}.json").read_text(encoding="utf-8")) for l in ("pt", "en", "es")}
pagina = (AQUI / "modelo.html").read_text(encoding="utf-8").replace(
    "__TEXTOS__", json.dumps(dados, ensure_ascii=False).replace("</", "<\\/"))
saida = AQUI / "index.html"
if "--conferir" in sys.argv:
    sys.exit(0 if saida.exists() and saida.read_text(encoding="utf-8") == pagina else 1)
saida.write_text(pagina, encoding="utf-8")
print(saida)

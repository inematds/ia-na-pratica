#!/usr/bin/env python3
"""Calibra um avaliador de IA com as suas notas. Sem API e sem dependências.

Uso: python3 kit/calibrar.py notas.csv [--regua "o que é bom"]

notas.csv: colunas item,sua_nota,nota_ia,motivo (notas de 0 a 10).
Cada 3ª linha fica RESERVADA para teste: ela mede o juiz e nunca entra no
pedido de ajuste (senão o juiz só decora as suas respostas).
"""
import argparse
import csv
import sys

COLUNAS = ("item", "sua_nota", "nota_ia", "motivo")


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f)
        faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
        if faltam:
            raise ValueError("faltam as colunas: " + ", ".join(faltam))
        linhas = []
        for n, linha in enumerate(leitor, start=2):
            try:
                sua = float(linha["sua_nota"].replace(",", "."))
                ia = float(linha["nota_ia"].replace(",", "."))
            except (ValueError, AttributeError):
                raise ValueError(f"linha {n}: nota não é número") from None
            if not (0 <= sua <= 10 and 0 <= ia <= 10):
                raise ValueError(f"linha {n}: nota fora de 0 a 10")
            linhas.append({"item": linha["item"], "sua": sua, "ia": ia,
                           "motivo": (linha["motivo"] or "").strip()})
    if len(linhas) < 6:
        raise ValueError("junte pelo menos 6 itens avaliados")
    return linhas


def separar(linhas):
    """(treino, reserva): a cada 3 linhas, a terceira é reserva."""
    treino = [x for i, x in enumerate(linhas) if i % 3 != 2]
    reserva = [x for i, x in enumerate(linhas) if i % 3 == 2]
    return treino, reserva


def medir(linhas):
    difs = [x["ia"] - x["sua"] for x in linhas]
    return {"n": len(difs),
            "perto": sum(abs(d) <= 1 for d in difs),
            "vies": sum(difs) / len(difs)}


T = {
    "pt": {"voce": "Você está aprendendo a avaliar como eu avalio.", "bom": "O que é bom, para mim: ",
           "longe": "Onde a sua nota ficou mais longe da minha:", "item": "- {item}: eu dei {sua:g}, você deu {ia:g}. Meu motivo: {motivo}",
           "sem": "(não escrevi)", "pede": ["Para cada um, diga onde você errou e por quê.", "Depois reescreva a sua régua em até 8 regras que eu consiga ler.",
           "Não mude a minha nota e não invente critério que meus motivos não sustentam."],
           "itens": "Itens: {n} ({a} para ajustar, {r} reservados para teste)", "ajuste": "Ajuste: {p} de {n} a até 1 ponto da sua nota",
           "teste": "Teste (reservados): {p} de {n} a até 1 ponto da sua nota", "juiz": "Nos reservados o juiz é {s} que você ({v:+.1f} ponto)",
           "mais": "mais generoso", "menos": "mais duro", "igual": "igual", "colar": "----- PEDIDO PARA COLAR NO JUIZ -----"},
    "en": {"voce": "You are learning to grade the way I grade.", "bom": "What good means to me: ",
           "longe": "Where your grade was furthest from mine:", "item": "- {item}: I gave {sua:g}, you gave {ia:g}. My reason: {motivo}",
           "sem": "(not written)", "pede": ["For each one, say where you went wrong and why.", "Then rewrite your rubric in at most 8 rules I can read.",
           "Do not change my grade and do not invent criteria my reasons do not support."],
           "itens": "Items: {n} ({a} to adjust, {r} held out for testing)", "ajuste": "Adjustment: {p} of {n} within 1 point of your score",
           "teste": "Test (held out): {p} of {n} within 1 point of your score", "juiz": "On held-out items the judge is {s} you ({v:+.1f} point)",
           "mais": "more generous than", "menos": "harsher than", "igual": "the same as", "colar": "----- PROMPT TO PASTE INTO THE JUDGE -----"},
    "es": {"voce": "Estás aprendiendo a evaluar como yo evalúo.", "bom": "Lo que es bueno, para mí: ",
           "longe": "Donde tu nota quedó más lejos de la mía:", "item": "- {item}: yo puse {sua:g}, tú pusiste {ia:g}. Mi motivo: {motivo}",
           "sem": "(no lo escribí)", "pede": ["Para cada uno, di dónde te equivocaste y por qué.", "Después reescribe tu criterio en 8 reglas como máximo que yo pueda leer.",
           "No cambies mi nota ni inventes criterios que mis motivos no respalden."],
           "itens": "Ítems: {n} ({a} para ajustar, {r} reservados para prueba)", "ajuste": "Ajuste: {p} de {n} a 1 punto o menos de tu nota",
           "teste": "Prueba (apartados): {p} de {n} a no más de 1 punto de tu puntaje", "juiz": "En los reservados el juez es {s} que tú ({v:+.1f} punto)",
           "mais": "más generoso", "menos": "más duro", "igual": "igual", "colar": "----- INSTRUCCIÓN PARA PEGAR EN EL JUEZ -----"},
}


def pedido_de_ajuste(treino, regua, lang="pt"):
    t = T[lang]
    piores = sorted(treino, key=lambda x: -abs(x["ia"] - x["sua"]))[:5]
    partes = [t["voce"], t["bom"] + regua, "", t["longe"]]
    for x in piores:
        partes.append(t["item"].format(item=x["item"], sua=x["sua"], ia=x["ia"], motivo=x["motivo"] or t["sem"]))
    return "\n".join(partes + [""] + t["pede"])


def relatorio(linhas, regua, lang="pt"):
    t = T[lang]
    treino, reserva = separar(linhas)
    a, r = medir(treino), medir(reserva)
    sentido = t["mais"] if r["vies"] > 0 else t["menos"] if r["vies"] < 0 else t["igual"]
    return "\n".join([
        t["itens"].format(n=len(linhas), a=a["n"], r=r["n"]),
        t["ajuste"].format(p=a["perto"], n=a["n"]),
        t["teste"].format(p=r["perto"], n=r["n"]),
        t["juiz"].format(s=sentido, v=r["vies"]),
        "",
        t["colar"],
        pedido_de_ajuste(treino, regua, lang),
    ])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Calibra um juiz de IA com as suas notas.")
    ap.add_argument("csv")
    ap.add_argument("--regua", default="(escreva aqui em uma frase)")
    ap.add_argument("--lang", choices=sorted(T), default="pt")
    a = ap.parse_args(argv)
    try:
        print(relatorio(ler(a.csv), a.regua, a.lang))
    except (OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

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


def pedido_de_ajuste(treino, regua):
    piores = sorted(treino, key=lambda x: -abs(x["ia"] - x["sua"]))[:5]
    partes = ["Você está aprendendo a avaliar como eu avalio.",
              f"O que é bom, para mim: {regua}", "",
              "Onde a sua nota ficou mais longe da minha:"]
    for x in piores:
        partes.append(f"- {x['item']}: eu dei {x['sua']:g}, você deu {x['ia']:g}. "
                      f"Meu motivo: {x['motivo'] or '(não escrevi)'}")
    partes += ["",
               "Para cada um, diga onde você errou e por quê.",
               "Depois reescreva a sua régua em até 8 regras que eu consiga ler.",
               "Não mude a minha nota e não invente critério que meus motivos não sustentam."]
    return "\n".join(partes)


def relatorio(linhas, regua):
    treino, reserva = separar(linhas)
    t, r = medir(treino), medir(reserva)
    sentido = "mais generoso" if r["vies"] > 0 else "mais duro" if r["vies"] < 0 else "igual"
    return "\n".join([
        f"Itens: {len(linhas)} ({t['n']} para ajustar, {r['n']} reservados para teste)",
        f"Ajuste: {t['perto']} de {t['n']} a até 1 ponto da sua nota",
        f"Teste (reservados): {r['perto']} de {r['n']} a até 1 ponto da sua nota",
        f"Nos reservados o juiz é {sentido} que você ({r['vies']:+.1f} ponto)",
        "",
        "----- PEDIDO PARA COLAR NO JUIZ -----",
        pedido_de_ajuste(treino, regua),
    ])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Calibra um juiz de IA com as suas notas.")
    ap.add_argument("csv")
    ap.add_argument("--regua", default="(escreva aqui em uma frase)")
    a = ap.parse_args(argv)
    try:
        print(relatorio(ler(a.csv), a.regua))
    except (OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

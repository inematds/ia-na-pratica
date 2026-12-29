# AI in practice: ask for more and check

[![AI in practice](guia/assets/banner.jpg)](https://inematds.github.io/ia-na-pratica/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free guide and kit for people who already use AI for one-off tasks and want to ask for more without losing control. You learn four ideas (hand over the goal, ask for a big target with a brake, use an outside judge, and look at other fields) and practice each one with your own work. It is based on our analysis of an interview with Felix, a product engineering lead at Anthropic. All you need is a browser and the AI you already use.

## 📖 User guide

Full guide: **https://inematds.github.io/ia-na-pratica/guia/en/**

Practice now: **https://inematds.github.io/ia-na-pratica/praticar/?l=en** · [Download the analysis as a PDF (in Portuguese)](guia/assets/ambicao-e-autonomia-ia.pdf) · [Build from scratch (playbook)](PLAYBOOK.en.md)

🎬 Vídeo: https://www.youtube.com/watch?v=8nr99uGC_1A

## Prompt to paste into your AI

```text
I want to practice delegating a goal instead of a task. My repetitive work is: (write here).
Ask whatever you need to find out the goal behind it. Then tell me what you would need to access,
how we will know it worked, and what you cannot change without asking me.
```

## How much it costs

The guide, the practice page, the PDF and the script are free and do not call any AI or API. You only need the AI you already use, on the plan you already have; its use follows that service's rules and pricing (check the official website).

## What's in the kit

This kit helps you turn small requests into goals that the AI can pursue and that you can check. For that, you get:

- **Practice page** (`praticar/`): six fill-in-and-copy exercises, in Portuguese, English and Spanish; works without internet once downloaded.
- **Judge calibrator** (`kit/calibrar.py`): compares your scores with the AI's, sets aside test items and builds the adjustment prompt.
- **Sample spreadsheet** (`kit/notas-exemplo.csv`): nine scored titles, to try it out.
- **Analysis as a PDF**: our view of the interview, with points of agreement and disagreement (in Portuguese).
- **Playbook**: how to build the same kit starting from an empty folder.
- **Tests** (`tests/`): check the calibrator and the practice page.

---

## Technical setup

Prerequisites: a browser for the practice page; Python 3 (no libraries) for the calibrator and the tests.

```bash
git clone https://github.com/inematds/ia-na-pratica && cd ia-na-pratica
xdg-open praticar/index.html                       # no macOS: open praticar/index.html
python3 kit/calibrar.py kit/notas-exemplo.csv --lang en --regua "o título diz o ganho"
python3 -m unittest discover -s tests
```

`notas.csv` has the columns `item,sua_nota,nota_ia,motivo` (scores from 0 to 10, at least 6 rows). Every third row is reserved for testing and is not included in the adjustment prompt.

Files: `praticar/textos.<idioma>.json` (texts) + `praticar/modelo.html` → `python3 praticar/montar.py` → `praticar/index.html`.

## The process, from start to finish

1. 🧠 Write or change the exercise in `praticar/textos.pt.json`.
2. 🤖 Translate into `textos.en.json` and `textos.es.json` with `inema-traduz`.
3. ⚙️ Build the page: `python3 praticar/montar.py`.
4. ⚙️ Test: `python3 -m unittest discover -s tests`.
5. 🧠 Guide: `novo-guia.py ia-na-pratica --idiomas` and `pronto-para-revisar.py ia-na-pratica`.
6. 🤖 Independent review before publishing.
7. ⚙️ Commit and push; GitHub Pages publishes.
8. 🧠 Portal (inema.club) and Telegram, once; videos through the channel queue (lives3, lives7 and lives8), then linked to the guide.

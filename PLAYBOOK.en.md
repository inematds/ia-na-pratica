# Playbook: from an empty folder to a practice kit

## 1. What you will build

```text
ia-na-pratica/
├── praticar/{textos.pt.json, textos.en.json, textos.es.json, modelo.html, montar.py, index.html}
├── kit/{calibrar.py, notas-exemplo.csv}
├── tests/test_kit.py
└── guia/            (explainer page + PDF, in Portuguese)
```

```mermaid
flowchart LR
  T[your work] --> E[exercise] --> P[copied prompt] --> IA[your AI]
  IA --> J[outside judge] --> N[your scores] --> C[calibrar.py] --> J
```

## 2. Step by step

### 2.1 Folder and exercises
`mkdir -p ia-na-pratica/{praticar,kit,tests,guia/assets} && cd ia-na-pratica && git init`

Each exercise is an item in `textos.pt.json`: `nome`, `para`, `campos` (`id`, `rotulo`, `exemplo`), `modelo` with `{id}` and `conferir`.

Prompt for Claude Code or Codex:
> Create `praticar/textos.pt.json` with six exercises: from task to goal; extreme target with a brake; a judge that didn't do the work; teaching the judge with my scores; verb instead of noun; cutting unused work. Short sentences, no jargon.

### 2.2 Page
Prompt:
> Create `praticar/modelo.html` (a single file, no libraries, no network) that reads the texts from the `__TEXTOS__` marker, builds the prompt as you fill it in, has a Copy button, language and theme switching, and uses `textContent` for what the person types. Create `montar.py` with `--conferir`.

Test: `python3 praticar/montar.py && xdg-open praticar/index.html`

### 2.3 Calibrator
Prompt:
> Create `kit/calibrar.py` (standard library only): it reads `item,sua_nota,nota_ia,motivo`, holds out every third line, measures hits within 1 point and the bias, and prints an adjustment prompt with the five largest deviations, without any held-out item.

Test: `python3 kit/calibrar.py kit/notas-exemplo.csv --lang en`

### 2.4 Tests
`python3 -m unittest discover -s tests` → `OK`. One test proves that a held-out item never appears in the prompt.

### 2.5 Publish
Commit, push and GitHub Pages (static workflow). No scheduling needed.

## 3. Definition of done
- Tests `OK`.
- All six exercises copy a prompt in all three languages.
- The page works with the internet turned off.
- You used a prompt on a real task and verified it using the "check" item.

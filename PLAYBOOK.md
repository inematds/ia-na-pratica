# Playbook: da pasta vazia ao kit de prática

## 1. O que você vai construir

```text
ia-na-pratica/
├── praticar/{textos.pt.json, textos.en.json, textos.es.json, modelo.html, montar.py, index.html}
├── kit/{calibrar.py, notas-exemplo.csv}
├── tests/test_kit.py
└── guia/            (página de entendimento + PDF)
```

```mermaid
flowchart LR
  T[seu trabalho] --> E[exercício] --> P[pedido copiado] --> IA[sua IA]
  IA --> J[juiz de fora] --> N[suas notas] --> C[calibrar.py] --> J
```

## 2. Passo a passo

### 2.1 Pasta e exercícios
`mkdir -p ia-na-pratica/{praticar,kit,tests,guia/assets} && cd ia-na-pratica && git init`

Cada exercício é um item de `textos.pt.json`: `nome`, `para`, `campos` (`id`, `rotulo`, `exemplo`), `modelo` com `{id}` e `conferir`.

Prompt para o Claude Code ou Codex:
> Crie `praticar/textos.pt.json` com seis exercícios: da tarefa ao objetivo; meta extrema com freio; juiz que não fez o trabalho; ensinar o juiz com as minhas notas; verbo no lugar do substantivo; cortar trabalho sem uso. Frases curtas, sem jargão.

### 2.2 Página
Prompt:
> Crie `praticar/modelo.html` (um arquivo, sem bibliotecas, sem rede) que lê os textos do marcador `__TEXTOS__`, monta o pedido ao preencher, tem botão Copiar, troca de idioma e tema, e usa `textContent` para o que a pessoa digita. Crie `montar.py` com `--conferir`.

Teste: `python3 praticar/montar.py && xdg-open praticar/index.html`

### 2.3 Calibrador
Prompt:
> Crie `kit/calibrar.py` (só biblioteca padrão): lê `item,sua_nota,nota_ia,motivo`, reserva cada terceira linha, mede acertos a até 1 ponto e o viés, e imprime um pedido de ajuste com os cinco maiores desvios, sem nenhum item reservado.

Teste: `python3 kit/calibrar.py kit/notas-exemplo.csv`

### 2.4 Testes
`python3 -m unittest discover -s tests` → `OK`. Um teste prova que item reservado nunca aparece no pedido.

### 2.5 Publicar
Commit, push e GitHub Pages (workflow estático). Não precisa de agendamento.

## 3. Critério de pronto
- Testes `OK`.
- Os seis exercícios copiam um pedido nos três idiomas.
- A página funciona com a internet desligada.
- Você usou um pedido num trabalho real e conferiu pelo item "confira".

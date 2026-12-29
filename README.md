# IA na prática: peça mais e confira

[![IA na prática](guia/assets/banner.jpg)](https://inematds.github.io/ia-na-pratica/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um guia e um kit gratuitos para quem já usa IA em tarefas soltas e quer pedir mais sem perder o controle. Você entende quatro ideias (entregar o objetivo, pedir uma meta grande com freio, usar um juiz de fora e olhar outras áreas) e pratica cada uma com um trabalho seu. A base é a nossa análise de uma entrevista com Felix, líder de engenharia de produtos da Anthropic. Precisa só de um navegador e da IA que você já usa.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/ia-na-pratica/guia/**

Praticar agora: **https://inematds.github.io/ia-na-pratica/praticar/** · [Baixar a análise em PDF](guia/assets/ambicao-e-autonomia-ia.pdf) · [Construir do zero (playbook)](PLAYBOOK.md)

🎬 Vídeo: https://www.youtube.com/watch?v=8nr99uGC_1A

## Pedido para colar na sua IA

```text
Quero praticar delegar um objetivo em vez de uma tarefa. O meu trabalho repetido é: (escreva aqui).
Pergunte o que precisar para descobrir o objetivo por trás dele. Depois diga o que precisaria acessar,
como vamos saber que funcionou e o que você não pode mudar sem me perguntar.
```

## Quanto custa

O guia, a página de prática, o PDF e o script são grátis e não chamam IA nem API. Você só precisa da IA que já usa, no plano que já tem; o uso dela segue as regras e o preço desse serviço (confira no site oficial).

## O que vem no kit

Este kit serve para você transformar pedidos pequenos em objetivos que a IA consegue perseguir e que você consegue conferir. Para isso, você recebe:

- **Página de prática** (`praticar/`): seis exercícios de preencher e copiar, em português, inglês e espanhol; abre sem internet depois de baixada.
- **Calibrador de juiz** (`kit/calibrar.py`): compara as suas notas com as da IA, separa itens de teste e monta o pedido de ajuste.
- **Planilha de exemplo** (`kit/notas-exemplo.csv`): nove títulos com nota, para experimentar.
- **Análise em PDF**: a nossa visão sobre a entrevista, com concordâncias e discordâncias (em português).
- **Playbook**: como montar o mesmo kit partindo da pasta vazia.
- **Testes** (`tests/`): conferem o calibrador e a página de prática.

---

## Instalação técnica

Pré-requisitos: navegador para a página de prática; Python 3 (sem bibliotecas) para o calibrador e os testes.

```bash
git clone https://github.com/inematds/ia-na-pratica && cd ia-na-pratica
xdg-open praticar/index.html                       # no macOS: open praticar/index.html
python3 kit/calibrar.py kit/notas-exemplo.csv --regua "o título diz o ganho"
python3 -m unittest discover -s tests
```

`notas.csv` tem as colunas `item,sua_nota,nota_ia,motivo` (notas de 0 a 10, pelo menos 6 linhas). Cada terceira linha fica reservada para teste e não entra no pedido de ajuste.

Arquivos: `praticar/textos.<idioma>.json` (textos) + `praticar/modelo.html` → `python3 praticar/montar.py` → `praticar/index.html`.

## O processo, do início ao fim

1. 🧠 Escrever ou mudar o exercício em `praticar/textos.pt.json`.
2. 🤖 Traduzir para `textos.en.json` e `textos.es.json` com `inema-traduz`.
3. ⚙️ Montar a página: `python3 praticar/montar.py`.
4. ⚙️ Testar: `python3 -m unittest discover -s tests`.
5. 🧠 Guia: `novo-guia.py ia-na-pratica --idiomas` e `pronto-para-revisar.py ia-na-pratica`.
6. 🤖 Revisão independente antes de publicar.
7. ⚙️ Commit e push; o GitHub Pages publica.
8. 🧠 Portal (inema.club) e Telegram, uma vez; vídeos pela fila do canal (lives3, lives7 e lives8), depois ligados ao guia.

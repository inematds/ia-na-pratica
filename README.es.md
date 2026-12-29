# IA en la práctica: pide más y verifica

[![IA en la práctica](guia/assets/banner.jpg)](https://inematds.github.io/ia-na-pratica/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Una guía y un kit gratuitos para quienes ya usan IA en tareas sueltas y quieren pedir más sin perder el control. Entiendes cuatro ideas (entregar el objetivo, pedir una meta grande con freno, usar un juez externo y mirar otras áreas) y practicas cada una con un trabajo tuyo. La base es nuestro análisis de una entrevista con Felix, líder de ingeniería de productos de Anthropic. Solo necesitas un navegador y la IA que ya usas.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/ia-na-pratica/guia/es/**

Practicar ahora: **https://inematds.github.io/ia-na-pratica/praticar/?l=es** · [Descargar el análisis en PDF (en portugués)](guia/assets/ambicao-e-autonomia-ia.pdf) · [Construir desde cero (playbook)](PLAYBOOK.es.md)

🎬 Vídeo: https://www.youtube.com/watch?v=8nr99uGC_1A

## Pedido para pegar en tu IA

```text
Quiero practicar cómo delegar un objetivo en lugar de una tarea. Mi trabajo repetido es: (escribe aquí).
Pregunta lo que necesites para descubrir el objetivo que hay detrás. Después di a qué necesitarías acceder,
cómo vamos a saber que funcionó y qué no puedes cambiar sin preguntarme.
```

## Cuánto cuesta

La guía, la página de práctica, el PDF y el script son gratis y no llaman a ninguna IA ni API. Solo necesitas la IA que ya usas, con el plan que ya tienes; su uso sigue las reglas y el precio de ese servicio (consúltalo en el sitio oficial).

## Qué incluye el kit

Este kit te sirve para convertir pedidos pequeños en objetivos que la IA puede perseguir y que tú puedes verificar. Para eso, recibes:

- **Página de práctica** (`praticar/`): seis ejercicios para completar y copiar, en portugués, inglés y español; una vez descargada, se abre sin internet.
- **Calibrador de juez** (`kit/calibrar.py`): compara tus notas con las de la IA, separa ítems de prueba y arma el pedido de ajuste.
- **Hoja de ejemplo** (`kit/notas-exemplo.csv`): nueve títulos con nota, para experimentar.
- **Análisis en PDF**: nuestra visión sobre la entrevista, con coincidencias y discrepancias (en portugués).
- **Playbook**: cómo armar el mismo kit partiendo de una carpeta vacía.
- **Pruebas** (`tests/`): verifican el calibrador y la página de práctica.

---

## Instalación técnica

Requisitos previos: navegador para la página de práctica; Python 3 (sin bibliotecas) para el calibrador y las pruebas.

```bash
git clone https://github.com/inematds/ia-na-pratica && cd ia-na-pratica
xdg-open praticar/index.html                       # en macOS: open praticar/index.html
python3 kit/calibrar.py kit/notas-exemplo.csv --lang es --regua "o título diz o ganho"
python3 -m unittest discover -s tests
```

`notas.csv` tiene las columnas `item,sua_nota,nota_ia,motivo` (notas de 0 a 10, al menos 6 filas). Cada tercera fila queda reservada para prueba y no entra en el pedido de ajuste.

Archivos: `praticar/textos.<idioma>.json` (textos) + `praticar/modelo.html` → `python3 praticar/montar.py` → `praticar/index.html`.

## El proceso, de principio a fin

1. 🧠 Escribir o cambiar el ejercicio en `praticar/textos.pt.json`.
2. 🤖 Traducir a `textos.en.json` y `textos.es.json` con `inema-traduz`.
3. ⚙️ Armar la página: `python3 praticar/montar.py`.
4. ⚙️ Probar: `python3 -m unittest discover -s tests`.
5. 🧠 Guía: `novo-guia.py ia-na-pratica --idiomas` y `pronto-para-revisar.py ia-na-pratica`.
6. 🤖 Revisión independiente antes de publicar.
7. ⚙️ Commit y push; GitHub Pages publica.
8. 🧠 Portal (inema.club) y Telegram, una vez; videos por la cola del canal (lives3, lives7 y lives8), después enlazados a la guía.

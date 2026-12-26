# Playbook: de la carpeta vacía al kit de práctica

## 1. Qué vas a construir

```text
ia-na-pratica/
├── praticar/{textos.pt.json, textos.en.json, textos.es.json, modelo.html, montar.py, index.html}
├── kit/{calibrar.py, notas-exemplo.csv}
├── tests/test_kit.py
└── guia/            (página explicativa + PDF en portugués)
```

```mermaid
flowchart LR
  T[tu trabajo] --> E[ejercicio] --> P[pedido copiado] --> IA[tu IA]
  IA --> J[juez externo] --> N[tus notas] --> C[calibrar.py] --> J
```

## 2. Paso a paso

### 2.1 Carpeta y ejercicios
`mkdir -p ia-na-pratica/{praticar,kit,tests,guia/assets} && cd ia-na-pratica && git init`

Cada ejercicio es un elemento de `textos.pt.json`: `nome`, `para`, `campos` (`id`, `rotulo`, `exemplo`), `modelo` con `{id}` y `conferir`.

Prompt para Claude Code o Codex:
> Crea `praticar/textos.pt.json` con seis ejercicios: de la tarea al objetivo; meta extrema con freno; juez que no hizo el trabajo; enseñar al juez con mis notas; verbo en lugar del sustantivo; recortar trabajo sin uso. Frases cortas, sin jerga.

### 2.2 Página
Prompt:
> Crea `praticar/modelo.html` (un archivo, sin bibliotecas, sin red) que lea los textos del marcador `__TEXTOS__`, arme el pedido al rellenar, tenga botón Copiar, cambio de idioma y de tema, y use `textContent` para lo que la persona escribe. Crea `montar.py` con `--conferir`.

Prueba: `python3 praticar/montar.py && xdg-open praticar/index.html`

### 2.3 Calibrador
Prompt:
> Crea `kit/calibrar.py` (solo biblioteca estándar): lee `item,sua_nota,nota_ia,motivo`, reserva cada tercera línea, mide los aciertos con hasta 1 punto de diferencia y el sesgo, e imprime un pedido de ajuste con las cinco mayores desviaciones, sin ningún elemento reservado.

Prueba: `python3 kit/calibrar.py kit/notas-exemplo.csv --lang es`

### 2.4 Pruebas
`python3 -m unittest discover -s tests` → `OK`. Una prueba demuestra que un elemento reservado nunca aparece en el pedido.

### 2.5 Publicar
Commit, push y GitHub Pages (workflow estático). No necesita programación periódica.

## 3. Criterio de terminado
- Pruebas `OK`.
- Los seis ejercicios copian un pedido en los tres idiomas.
- La página funciona con internet desconectado.
- Usaste un pedido en un trabajo real y lo verificaste con el apartado "comprueba".

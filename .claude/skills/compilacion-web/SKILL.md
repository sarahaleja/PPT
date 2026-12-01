---
name: compilacion-web
description: "Compilación del sitio y verificación determinista."
disable-model-invocation: true
---

# compilacion-web

1. `for f in animaciones/generar_*.py; do python3 "$f"; done`
2. `python3 scripts/md_a_html.py docs/modelo_wu paginas/modelo_wu.html`, ídem `docs/correcciones` y `docs/03_fisica_material.md`.
3. `python3 scripts/indice.py` y `python3 scripts/verificar.py` (contenido, HTML, enlaces).
4. Captura con Playwright (Node) de las secciones cambiadas: cero errores de JS y cero `mjx-merror`.
5. El workflow `.github/workflows/paginas.yml` repite 1 a 3 en GitHub.

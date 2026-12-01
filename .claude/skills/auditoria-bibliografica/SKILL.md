---
name: auditoria-bibliografica
description: "Recuperación bibliográfica selectiva mediante fichas; citas con página."
disable-model-invocation: true
---

# auditoria-bibliografica

1. Busca la magnitud o ecuación en `bibliografia/indice.md`; si no está, abre la ficha de la fuente en `bibliografia/fichas/`.
2. Abre el PDF solo en las páginas que indique la ficha (`pdftoppm -f N -l N -r 110`); confirma las ecuaciones en la imagen, no en pdftotext.
3. Al consultar algo nuevo, añádelo a la ficha (página del archivo, página impresa, qué contiene) con el formato de `${CLAUDE_SKILL_DIR}/ficha_modelo.md` y regenera el índice con `python3 scripts/indice_bibliografia.py`.
4. Cita textual en inglés con página; separa fuente de inferencia propia; datos de Pisa y de Agüero solo por ubicación.

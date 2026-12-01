---
name: trazabilidad
description: "Localiza observaciones S, correcciones C, ecuaciones de Wu, diagramas y simulaciones del repositorio PPT y sus dependencias sin abrir documentos completos. Úsala antes de leer cualquier documento científico."
---

# trazabilidad

1. Regenera si hace falta: `python3 scripts/indice.py`.
2. Busca en `contexto/indice.md` con Grep (por ejemplo `grep -n 'S5.3\|C6' contexto/indice.md`): da archivo:línea, clasificación, vacío y correcciones citadas.
3. Lee solo el rango indicado. Para saber qué afecta a qué, busca el identificador en la columna de correcciones citadas y en `docs/04_acople.md`.
4. Notación y equivalencias: `contexto/memoria/notacion.md`.

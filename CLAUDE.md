# CLAUDE.md: repositorio PPT (Sarah Cabeza)

Trabajo de grado en Ingeniería Física (Universidad del Cauca). Director: Diego Coral. Colaboración con Manuel Saravia (U. Pisa).
Objetivo: auditar paso a paso el modelo de ablación por arco del PTFE de Wu et al. (2025, cap. 2), identificar sus vacíos y
complementarlos con la física del material (modelo de tiempos característicos τ propuesto por el profesor Coral), para luego
acoplarlo al motor APPT de Pisa.

## Reglas que nunca cambian

- Todo en español, primera persona, voz de Sarah; sin emojis; sin raya ni semirraya. Detalle: `contexto/reglas_escritura.md`.
- Commits: autora única `git -c user.name="sarahaleja" -c user.email="sarahaleja@users.noreply.github.com" commit`; nunca coautor Claude ni enlaces de sesión.
- Ningún cambio en hipótesis, ecuaciones, resultados numéricos o conclusiones sin autorización de Sarah: primero el hallazgo
  fundamentado (nivel R, F, C o M, cuenta reproducible, archivo:línea), luego la autorización, luego el cambio.
- No subir datos de Pisa ni de Agüero sin permiso. No mencionar de dónde salió el formato.
- No fusionar a `main` sin autorización.

## Protocolo de lectura (obligatorio)

1. Empezar por `contexto/indice.md` (observaciones S, correcciones C, ecuaciones, diagramas) y `contexto/memoria/estado.md`.
2. Buscar con Grep y leer por rango (`offset`/`limit` o `sed -n`); nunca un documento entero si basta una sección.
3. Los documentos están partidos: `docs/modelo_wu/pasoNN.md`, `docs/correcciones/cNN.md`. Abrir un paso a la vez.
4. No leer en rutina: `vendor/`, `paginas/*.html`, `animaciones/*.svg` y `*.html`, salidas de `*.ipynb`, `contexto/verificacion_referencia.json`.
   Para auditar contenido se lee el Markdown, nunca su HTML, y nunca ambos a la vez.
5. Cargar `contexto/reglas_escritura.md` o `contexto/formato_documentos.md` solo al redactar; `contexto/fuentes.md` solo al citar.
6. Memoria en `contexto/memoria/` (estado, decisiones D-n, hipótesis H-n, validaciones V-n, pendientes P-n, notación): un dato vive
   en un solo archivo y los demás lo citan por identificador.

## Operación

- Compilar: `python3 animaciones/generar_*.py`; `python3 scripts/md_a_html.py docs/modelo_wu paginas/modelo_wu.html`;
  `... docs/correcciones paginas/correcciones.html`; `... docs/03_fisica_material.md paginas/fisica_material.html`; `python3 scripts/indice.py`.
- Verificar siempre antes de un commit: `python3 scripts/verificar.py` (contenido, HTML y enlaces). Tras un cambio autorizado de
  contenido, regenerar la referencia con `--referencia` en el mismo commit y decirlo en el mensaje.
- Verificaciones, índices y compilación se hacen con scripts, no con agentes. Plan vigente: `contexto/plan_reorganizacion.md`.

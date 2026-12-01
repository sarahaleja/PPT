# Plan de reorganización del repositorio (rama `reorganizacion-repositorio`)

Objetivo: reducir el contexto que consume cada sesión sin modificar el contenido científico ni la apariencia de GitHub Pages.

## Diagnóstico (1 dic 2026; tokens ≈ bytes/4)

| Grupo | Archivos | Tamaño | Tokens aprox. | Lectura rutinaria |
|---|---|---|---|---|
| vendor/mathjax | 2 | 2070 KB | 530 k | nunca |
| notebooks .ipynb (con salidas) | 11 | 869 KB | 222 k | nunca completos |
| HTML generado (paginas/, animaciones/*.html) | 8 | 305 KB | 78 k | nunca para auditar |
| Markdown | 7 | 172 KB | 44 k | por sección |
| Python | 15 | 103 KB | 26 k | por función |
| SVG | 18 | 72 KB | 18 k | nunca |

`docs/01_modelo_wu.md`: 1826 líneas, 125 KB (~33 k tokens) en un solo archivo; cada paso ocupa 6 a 16 KB.
`docs/02_correcciones.md`: 366 líneas, 20 KB. `CLAUDE.md`: 149 líneas, 11 KB (~3 k tokens cargados en cada turno).
84 observaciones S, 29 ecuaciones citadas, 10 correcciones.

## Migración

1. **Partición determinista (script, sin reescritura por el modelo).** `scripts/partir_docs.py` corta por encabezados `## `:
   `docs/modelo_wu/00_cabecera.md`, `paso00.md` a `paso11.md`, `referencias.md`; `docs/correcciones/00_cabecera.md`, `c01.md` a `c10.md`,
   `referencias.md`. Los textos se copian byte a byte. Los enlaces `02_correcciones.md#cn` y `01_modelo_wu.md` se conservan
   porque el HTML sigue siendo una sola página por documento.
2. **Conversor.** `scripts/md_a_html.py` acepta un directorio y concatena sus partes en orden antes de convertir; la salida
   (`paginas/modelo_wu.html`, `paginas/correcciones.html`, `paginas/fisica_material.html`) debe ser idéntica byte a byte a la actual.
   Los archivos monolíticos `docs/01_modelo_wu.md` y `docs/02_correcciones.md` se sustituyen por un índice breve que enlaza las partes.
3. **CLAUDE.md mínimo (≤ 40 líneas).** Solo: propósito, reglas de commit, prohibiciones, protocolo de lectura y punteros.
   Se trasladan sin cambios a `contexto/`: `reglas_escritura.md`, `formato_documentos.md`, `estado.md` (tabla de pasos y C1 a C10),
   `hallazgos.md`, `plan_fisica_material.md`, `fuentes.md`.
4. **Protocolo de lectura** (en CLAUDE.md): buscar con Grep o `scripts/indice.py` y leer por rango; abrir un paso a la vez;
   nunca leer `paginas/`, `vendor/`, `animaciones/*.svg|*.html`, salidas de `.ipynb`; no abrir Markdown y HTML a la vez.
   `.claudeignore` no existe como mecanismo estándar: la exclusión se declara en el protocolo y en `contexto/no_leer.txt`.
5. **Índice científico.** `scripts/indice.py` genera `contexto/indice.md` (tabla: identificador S, C o Ec. → archivo:línea, título,
   clasificación, vacío, correcciones y pasos que cita). Se regenera en cada build; se consulta en lugar de los documentos.
6. **GitHub Actions.** `.github/workflows/paginas.yml`: en cada push a `main`, ejecuta los generadores de `animaciones/`,
   el conversor y el índice, y publica con Pages (artefacto) conservando `index.html`, `paginas/`, `animaciones/`, `vendor/`.
   Mientras Pages siga sirviendo desde la rama, el workflow verifica que el HTML versionado esté al día y falla si no.
7. **Verificación determinista** (`scripts/verificar.py`): (a) concatenación de las partes == archivo original (hash SHA-256);
   (b) HTML regenerado == HTML anterior (hash); (c) conteo de identificadores S, C, Ec., fórmulas `$$` y enlaces; (d) todos los
   `href` internos y anclas `#cn` resuelven; (e) captura con Playwright sin errores de JS ni `mjx-merror`, y cada SVG o HTML de
   `animaciones/` referenciado existe y se incrusta.

## Orden de trabajo

Commit 1: scripts de verificación y hashes de referencia. Commit 2: partición + conversor (verificación a y b). Commit 3: índice.
Commit 4: CLAUDE.md y `contexto/`. Commit 5: workflow. Fusión a `main` solo tras la verificación completa y con aprobación de Sarah.

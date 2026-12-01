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

---

# Ampliación: subagentes y Skills de Claude Code

Versión instalada: Claude Code 2.1.333. Formatos previstos: subagentes en `.claude/agents/<nombre>.md` (frontmatter `name`,
`description`, `tools`, `model`; cuerpo = instrucciones del sistema) y Skills en `.claude/skills/<nombre>/SKILL.md` (frontmatter
`name`, `description`, `disable-model-invocation`, `allowed-tools`; archivos de referencia junto a `SKILL.md` que se leen solo
cuando la Skill los nombra). Antes de escribirlos, la fase 6 valida cada campo contra la documentación de esta versión
(agente `claude-code-guide`) y con una invocación de prueba; un campo no reconocido se elimina, no se adivina.

## Principios de consumo

1. Un subagente arranca sin contexto y debe releer lo que necesita: solo se delega cuando la tarea lee mucho y devuelve poco
   (auditar un paso completo, correr una simulación larga, compilar y verificar el sitio). Las ediciones pequeñas y las
   preguntas puntuales se resuelven en la sesión principal.
2. Nunca dos agentes en paralelo sobre la misma fuente (por ejemplo, el mismo paso o el mismo PDF).
3. Cada agente recibe en su encargo los identificadores exactos (paso, S, C, Ec.) y lee por rango a partir de `contexto/indice.md`;
   nunca recibe ni carga documentos completos.
4. Ningún agente precarga Skills; la Skill se invoca cuando el encargo la exige.
5. Las comprobaciones repetibles (hashes, conteos, enlaces, compilación, índice, ejecución de notebooks) son scripts, no razonamiento.
6. El consumo se mide sumando la sesión principal y todos los subagentes (fase 7).

## Subagentes (`.claude/agents/`)

| Agente | Responsabilidad | Herramientas | Restricciones | Modelo | Contexto que lee | Entrega |
|---|---|---|---|---|---|---|
| `auditor-fisico-matematico` | verificar ecuaciones, unidades, signos, balances y demostraciones de un paso o corrección contra el PDF de Wu | Read, Grep, Glob, Bash (solo `python3` de cálculo y `pdftoppm`/`pdftotext`) | sin Edit ni Write; no toca `docs/`; no abre HTML ni notebooks | el más capaz disponible (razonamiento) | `contexto/indice.md`, la parte de `docs/` indicada, páginas del PDF indicadas | lista de hallazgos: identificador, archivo:línea, cuenta reproducible, veredicto (confirma, refuta, pendiente) |
| `editor-cientifico` | redactar o revisar texto en la voz de Sarah según `contexto/reglas_escritura.md` y `formato_documentos.md` | Read, Grep, Edit (solo `docs/**`) | no cambia números, ecuaciones ni conclusiones; no crea archivos fuera de `docs/` | intermedio | reglas de escritura, la parte de `docs/` indicada, hallazgos ya verificados | diff aplicado y lista de cambios por regla |
| `agente-computacional` | simulaciones, notebooks, sensibilidad de malla, cifras para el texto | Read, Grep, Bash, Edit y Write (solo `simulaciones/**`) | no edita `docs/`; ejecuta notebooks con `nbconvert` y entrega solo las cifras impresas | intermedio | `simulaciones/README.md`, el módulo usado, parámetros del encargo | tabla de resultados con el comando que la reproduce |
| `agente-web` | conversor, animaciones, índice, workflow de Pages, verificación del sitio | Read, Grep, Bash, Edit y Write (solo `scripts/**`, `animaciones/*.py`, `.github/**`, `index.html`) | no edita `docs/` ni `simulaciones/`; nunca lee `paginas/` ni `vendor/` para auditar contenido | rápido | `scripts/verificar.py`, salida de los scripts | informe de verificación: hashes, enlaces, errores JS/MathJax, captura |

Las rutas permitidas se imponen con reglas de permiso por agente donde la versión lo admita; donde no, la restricción va en las
instrucciones del agente y `scripts/verificar.py` comprueba después que no se tocaron rutas ajenas (`git diff --name-only`).

## Skills (`.claude/skills/`)

Todas son metodologías breves (`SKILL.md` de 30 a 60 líneas) que apuntan a referencias existentes; ninguna copia texto científico.

| Skill | Invocación | Contenido de `SKILL.md` | Referencias de carga progresiva |
|---|---|---|---|
| `auditoria-fisica` | manual | lista de comprobación: conservación de energía y masa, signos con la convención C3, órdenes de magnitud, dominio de validez | `contexto/estado.md` (C1 a C10) |
| `auditoria-matematica` | manual | homogeneidad dimensional, regla de la cadena, soluciones analíticas, verificación simbólica con sympy | plantilla `verificar_simbolico.py` |
| `auditoria-escritura` | manual | reglas obligatorias (voz, guiones, cuentas en *Paso k.*, clasificación SN.k) y cómo comprobarlas con Grep | `contexto/reglas_escritura.md`, `contexto/formato_documentos.md` |
| `auditoria-bibliografica` | manual | cita textual con página, separación fuente e inferencia, lectura visual, referencias no consultadas | `contexto/fuentes.md` |
| `analisis-calculos` | manual | reproducir cada número de una fila: entradas, fórmula, script mínimo, comparación | ninguna |
| `validacion-numerica` | manual | convergencia de malla, estabilidad del paso de tiempo, balance de energía, comparación con figuras | `simulaciones/README.md` |
| `trazabilidad` | automática | cómo usar `scripts/indice.py` para localizar S, C, Ec. y sus dependencias sin abrir documentos | `contexto/indice.md` |
| `compilacion-web` | manual | orden de generación, `scripts/verificar.py`, captura Playwright | ninguna |
| `cierre-sesion` | manual | actualizar `contexto/estado.md` y `contexto/hallazgos.md`, regenerar índice, verificar, commit con la autoría de Sarah | `contexto/estado.md` |

Solo `trazabilidad` queda con descubrimiento automático, porque es el punto de entrada de casi cualquier consulta; el resto lleva
`disable-model-invocation: true` y se invoca con `/nombre`, de modo que sus descripciones no se cargan en cada turno.

## Fases añadidas al orden de trabajo

- **Fase 6 (commit 6):** subagentes y Skills, validados campo por campo contra la versión instalada; prueba de invocación de cada uno
  sobre una tarea mínima (por ejemplo, `auditor-fisico-matematico` sobre S8.5) y comprobación con `git diff --name-only` de que
  cada agente respeta sus rutas.
- **Fase 7 (sin commit de contenido): pruebas comparativas.** Tres tareas equivalentes, antes (rama `main`, sin agentes ni Skills)
  y después (rama de reorganización):
  1. auditar la demostración de S5.3 y reproducir sus cifras;
  2. responder dónde se usa C6 y qué resultados cambia;
  3. regenerar el sitio y verificarlo.

  Para cada una registro, en `contexto/pruebas_comparativas.md`: tokens de entrada y salida de la sesión principal y de cada
  subagente (de las transcripciones de sesión, `usage` por mensaje), tiempo total, archivos leídos y bytes leídos (de las llamadas
  a herramientas), calidad (las mismas cifras y veredictos que el documento validado, contados como aciertos sobre una lista
  cerrada) y preservación (`scripts/verificar.py` sin diferencias). El criterio de adopción es menor consumo total con igual calidad;
  si un agente consume más de lo que ahorra, se retira.

La fusión a `main` sigue requiriendo la verificación completa y la autorización de Sarah.

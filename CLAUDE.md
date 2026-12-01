# CLAUDE.md: repositorio PPT (Sarah Cabeza)

Trabajo de grado en Ingeniería Física (Universidad del Cauca). Director: Diego Coral. Colaboración con Manuel Saravia (U. Pisa).
Objetivo: auditar paso a paso el modelo de ablación por arco del PTFE de Wu et al. (2025, cap. 2), identificar sus vacíos y
complementarlos con la física del material (modelo de tiempos característicos τ propuesto por el profesor Coral), para luego
acoplarlo al motor APPT de Pisa.

## Reglas de escritura (obligatorias)

- Todo en español, en primera persona y con la voz de Sarah ("Calculé", "Encontré"). Nada de estilo de asistente.
- Sin emojis en ningún archivo. Clasificación de cada observación (con su identificador SN.k entre paréntesis en el título):
  Consistencia, Supuesto explícito, Supuesto implícito, Información insuficiente, Limitación física, Inconsistencia matemática,
  Inconsistencia física, Pendiente de verificación. Una simplificación no es un error; evaluar su relevancia en el dominio del modelo.
- Registro académico: lenguaje técnico preciso, sin coloquialismos ni analogías simplistas; párrafos argumentativos antes que listas.
  Grado de certeza proporcional a la evidencia (demostrar, verificar, inferir, sugerir); una coincidencia numérica es evidencia, no prueba.
  Precisión de magnitudes: densidad de flujo de calor (W/m²), potencia por unidad de área, generación volumétrica (W/m³), energía (J o J/m²),
  flujo másico por unidad de área (kg/(m²·s)).
- Sin guiones de puntuación (ni raya ni semirraya): títulos con dos puntos ("## Paso 4: Cambio de fase"), rangos con "a"
  ("Ecs. 2.6 a 2.10"), celdas vacías con "no aplica". Se conservan la notación química (C–C) y los nombres propios (Beer-Lambert).
- Redacción: frases completas y cohesionadas, conectores claros, buena puntuación, un párrafo por idea.
- Cuentas: nunca varias ecuaciones dentro de un párrafo o de un punto de lista. Definiciones en tabla (término, expresión, qué es);
  cada paso como "*Paso k.* texto que explica qué se hace" (en cursiva, se ve como etiqueta) y debajo su ecuación en línea aparte con $$ ... $$ (ver S3.1 y S3.5).
- Commits: autora única `sarahaleja <sarahaleja@users.noreply.github.com>`, mensajes cortos en su voz. Nunca coautor Claude ni enlaces de sesión.
  Usar `git -c user.name="sarahaleja" -c user.email="sarahaleja@users.noreply.github.com" commit`.
- No mencionar Atlas ni de dónde salió el formato.
- En `docs/01_modelo_wu.md` y `docs/02_correcciones.md` solo se usa lo que dice Wu (y fuentes de su linaje, como Gatsonis et al. 2007).
  Los datos del análisis del material de Sarah van en `docs/03_fisica_material.md` y `docs/04_acople.md`.
- Al mencionar un paso, nombrarlo y citar las ecuaciones de Wu: "Paso 4 (cambio de fase, Ecs. 2.6 a 2.10)". Nunca "Paso 4" solo.
- Citar a Wu textualmente en inglés con página. Separar siempre fuente de inferencia propia ("es una inferencia mía").
  Las lecturas de figuras se marcan como "lectura visual".
- Antes de afirmar algo del libro, verificarlo en el PDF (pdftotext pierde símbolos: confirmar ecuaciones en la imagen de la página).

## Formato de los documentos

Paso (en `docs/01_modelo_wu.md`), ver Pasos 0 a 3 como modelo:

```
## Paso N: Título descriptivo
**Objetivo:** ...
**Referencia en el modelo original:** sección, Ecs., páginas.
(párrafo y diagramas generales del paso)
### Nombre de la fila
#### Formulación original
... *Función en el modelo.* ...
#### Evaluación
**Clasificación: <categoría dominante de la fila>**
**SN.k · Título (categoría)**
*Fundamento físico.* / *Demostración.* con *Paso k.* y ecuación aparte / *Evaluación cuantitativa.* /
*Origen de la inconsistencia.* / *Implicaciones sobre el modelo.*
Vacío: tipo A | B | C (desde el Paso 4)
[Ver corrección Cn](02_correcciones.md#cn)
[Ver simulación del Paso N](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/pasoN_nombre.ipynb)
> **Síntesis del paso N:** ...
>
> **Implicación para el paso siguiente:** ...
```

- Inconsistencias: siempre una *Demostración* (cuenta explícita hasta la contradicción) y su representación gráfica
  (diagrama en la columna izquierda, SVG de 520 px de ancho, o en el encabezado del paso si explica varias filas).
- Corrección (en `docs/02_correcciones.md`): `<a id="cn"></a>`, `## Cn: Título (corrección propuesta si aplica)`, filas con
  `#### Planteamiento de Wu` y `#### Corrección`, nota de *Alcance* y bloque de resultado.
- Matemáticas: no usar `\,` (GitHub lo altera); usar `~`. En tablas usar `\lvert ... \rvert` en vez de `|`.
- Sin gráficas de matplotlib en los documentos. Solo diagramas explicativos en `animaciones/` (generador .py + SVG fijo para GitHub;
  si existe `NOMBRE.html`, el conversor reemplaza la imagen por ese fragmento interactivo). Página limitada a 1180 px.
- Numeración de supuestos por paso: S0.x, S1.x, ... Corrección siguiente: C11.

## Construir y verificar

```
pip install markdown
python3 animaciones/generar_*.py
python3 scripts/md_a_html.py docs/01_modelo_wu.md paginas/modelo_wu.html
python3 scripts/md_a_html.py docs/02_correcciones.md paginas/correcciones.html
python3 scripts/md_a_html.py docs/03_fisica_material.md paginas/fisica_material.html
```

- Una sola verificación por bloque: generar, revisar errores de JS y una captura con Playwright. MathJax está incluido en
  `vendor/mathjax/tex-svg.js` (las páginas lo cargan de ahí y solo usan el CDN como respaldo), así que las capturas locales funcionan sin red.
- Notebooks de Colab autocontenidos (sin importar archivos del repo); ejecutar su código antes de subir.
- Simulación reutilizable: `simulaciones/propiedades_wu.py`, `circuito_wu.py`, `etapa1_wu.py`. Para los pasos 4–7 escribir un único
  simulador de las tres etapas y reusarlo.
- Ritmo: dos pasos por turno (4–5, 6–7, 8–9, 10–11); respuestas cortas en el chat.

## Estado

| Paso | Tema | Estado |
|---|---|---|
| 0 | Escenario y supuestos globales | Ambiguo |
| 1 | Propiedades (Tabla 2.1) | Ambiguo (C1 propuesta) |
| 2 | Fuente de calor | Ambiguo (C2 propuesta) |
| 3 | Calentamiento sin fusión (Ecs. 2.1–2.5) | Error (C3, C4) |
| 4 | Cambio de fase (Ecs. 2.6–2.10) | Error (C5) |
| 5 | Frente de fusión (Ecs. 2.11–2.13) | Error (C6, C7) |
| 6 | Ablación y recesión (Ecs. 2.14–2.15) | Consistente (C1; S6.2 tipo C) |
| 7 | Enfriamiento natural (Ecs. 2.16–2.20) | Ambiguo (C8; S7.5 tipo C) |
| 8 | Transformación de coordenadas (Ecs. 2.21, 2.23–2.26) | Error (C9) |
| 9 | Malla (Ec. 2.22) | Ambiguo (C10 propuesta) |
| 10 | Validación (Ecs. 2.27–2.29) | Consistente, alcance limitado |
| 11 | Resultados (Figs. 2.8–2.14) | Reproducido en orden de magnitud |

C1 densidad de referencia (ρ_ref = 1933 frente a ρ_c(298) = 2168; solo afecta la recesión). C2 flujo: la Fig. 2.8 corresponde a
0.05|V_C I|/A_g, que entrega 9.1 % de E0 = 13.5 J; propuesta 0.05 I²R_eq/A_g (5 %). C3 convención de signos (x desde la cola;
calor que entra +k ∂T/∂x). C4 energía del arco contada dos veces (superficie + volumen; 5.4 % en 1 cm). C5 Ec. 2.6 sin signo igual; Ec. 2.10 con signo C3,
forma ṁ C_a(T_s) T_s (la Fig. 2.3 da W/m³); el término retira el 17 % de la energía y lleva T_s máx 1527 → 1470 K y ṁ máx 460 → 156
(Wu: 1439 K, ~185). C6 Stefan sin (1−R_r)I(s_m): con él el material recibe 195 % y el fundido llega a 1.59 µm (Wu 2.15), sin él 0.58 µm.
C7 s_m = s(t0) − ∫v_m dt. Paso 6: Figs. 2.8 y 2.10 coherentes (~37 µg, Δs ≈ 0.03 µm); mis simulaciones 80 a 152 µg.
C8 notación única en el enfriamiento (Q_m = Q_p; la Ec. 2.18 usa C_m: respalda C_a en C5). S7.5: τ(700 K) = 2.6e6 s, sin ablación tardía.
C9 Ec. 2.26 con 1/(s−θ)², Q = Q_p; transformación indefinida si s − θ = 0. C10 malla: T_s máx 1368 (80 nm), 1437 (20 nm, = Wu),
1483 (4 nm); ṁ y espesor estables (<10 %). Simulador: `simulaciones/ablacion_wu.py` (celdas de 8 nm, ~90 s por 50 µs con numba).

## Auditoría del capítulo 2: completa

Pasos 0 a 11 escritos. P10: 2.27 correcta (ΔT_s = 195 K); propiedades de validación ≠ Tabla 2.1; sin fusión ni fronteras móviles;
Kemp con raíz correcta; Δh de la Fig. 2.7 ≈ 2e4–6e4 J/kg (≪ H_p); a/v² ≈ 4–17 µs ≫ 0.3 µs. P11: L = 4, 24, 44 nH son totales;
tendencias reproducidas; masa por pulso no crece al bajar L (109, 120, 143 µg). Siguiente: `docs/03_fisica_material.md` y `docs/04_acople.md`.
No verifiqué la relación con los escenarios de Gatsonis et al. (2007).

## Estrategia para los vacíos

Cada hallazgo es de un tipo: A error de escritura (se corrige), B dato sin anclar (lo cierra el bloque del material),
C física ausente (lo cierra el modelo nuevo de τ). Desde el Paso 4 cada fila lleva "Vacío: tipo ...", sin datos del material.
- `docs/03_fisica_material.md`: el bloque invariante del material y los relojes τ.
- `docs/04_acople.md`: tabla de vacíos → τ → dato del bloque → verificación, y el modelo de dos capas: (1) Wu corregido (C1–Cn)
  verificado contra sus figuras; (2) extensiones tipo C: balance de volátiles con τ_trans y Da, retardo de ablación, partículas.
  Prueba final con el APPT de Pisa (~22 µg por pulso). No subir datos de Pisa ni de Agüero sin permiso.

## Plan para `docs/03_fisica_material.md`

- Fuente principal: Drive, "Sarah Cabeza/versiones/marco_teoricoult.docx" (id 1Az8Ozm2smm-_DBtqbXBtuR7AVz20cF5l,
  la versión más reciente, 16 nov 2026). Leerlo con `read_file_content` antes de escribir; contrastar cada valor del borrador actual.
- Mismo registro que `01`: secciones con tabla (magnitud, valor, origen, estado epistémico: medido, calculado, inferido, pendiente),
  párrafos argumentativos y cuentas como "*Paso k.*" con ecuación aparte. Aquí sí van los datos del material de Sarah.
- Contenido: (1) estabilidad molecular y relación con H_p y E_T de Wu; (2) estructura, cristalinidad y densidad (cierra C1: ρ = 2169);
  (3) propiedades térmicas y su rango de validez en el fundido (cierra S1.1); (4) relojes τ_0, τ_quim, τ_th, τ_trans, τ_ac, τ_visc
  evaluados en el pulso (µs, nm) con los números de la auditoría; (5) Da en la piel de reacción y el umbral de D_v; (6) mapa de
  regímenes (diagrama SVG). Cada sección termina indicando qué vacío B o C de `04_acople.md` cierra.
- La pestaña ya existe: `paginas/fisica_material.html`, enlazada desde `index.html` (tarjeta "En construcción"; cambiar el estado al terminar).
- Pendiente crítico: D_v(T) del C₂F₄ en PTFE fundido (sin dato: declarar rango y sensibilidad de Da).

## Fuentes

- Wu et al. (2025), CC BY 4.0. PDF en Drive, "Sarah Cabeza/MODELO NUMÉRICO/Numerical Simulation of Pulsed Plasma Thruster.pdf"
  (19 MB: el conector no lo descarga; pedirlo como archivo subido). Capítulo 2 = páginas 33–50 del PDF (página del libro + 12).
- Drive, carpeta "Sarah Cabeza" (compartida por dfcoral): Gatsonis, Juric, Stechmann y Byrne (2007), AIAA 2007-5227
  ("Numerical Analysis of Teflon Ablation in Pulsed Plasma Thrusters.pdf", fuente con texto codificado: leer como imagen);
  marco teórico (docx) y presentación del bloque invariante.
- Agüero et al. (2025), IEPC-2025-184: APPT de Pisa, C0 = 15 µF, V0 = 1830 V (25.1 J), R_ext = 27 mΩ, L_ext = 250–349 nH,
  Isp ~700 s, I_bit ~155 µN·s, ~22 µg por pulso. Su ablación es ṁ ∝ μ0 I²/U_crit (Ec. 9), a reemplazar; su τ es un parámetro de
  difusión magnética, no el τ0 térmico.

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
- Numeración de supuestos por paso: S0.x, S1.x, ... Corrección siguiente: C5.

## Construir y verificar

```
pip install markdown
python3 animaciones/generar_*.py
python3 scripts/md_a_html.py docs/01_modelo_wu.md paginas/modelo_wu.html
python3 scripts/md_a_html.py docs/02_correcciones.md paginas/correcciones.html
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
| 4–11 | | Pendiente |

C1 densidad de referencia (ρ_ref = 1933 frente a ρ_c(298) = 2168; solo afecta la recesión). C2 flujo: la Fig. 2.8 corresponde a
0.05|V_C I|/A_g, que entrega 9.1 % de E0 = 13.5 J; propuesta 0.05 I²R_eq/A_g (5 %). C3 convención de signos (x desde la cola;
calor que entra +k ∂T/∂x). C4 energía del arco contada dos veces (superficie + volumen; 5.4 % en 1 cm).

## Hallazgos ya calculados para los pasos 4–11 (falta escribirlos)

- Paso 4 (Ecs. 2.6–2.10): Ec. 2.8 bien escrita, exp(−B_p/T). Ec. 2.10: la Fig. 2.3 escribe −ṁ C_s ∂T_g/∂x (W/m³, dimensionalmente
  incorrecto) y la ecuación −ṁ C_s T_s (W/m²); justificar el término (posible doble conteo con Q_p). Signos C3 y doble conteo C4 con α_a.
- Paso 5 (Ecs. 2.11–2.13): el término +(1−R_r)I(x,t) en la condición de Stefan suma en la interfaz casi todo el flujo superficial
  (α ≈ 0): v_m ≈ I0/(ρ H_m) ≈ 8 m/s. Explicación más probable de que la Fig. 2.10 dé un fundido de ~2.1 µm a ~3 µs, cuando mi
  simulación con la Tabla 2.1 da 0.59 µm máximo (resolidifica a ~12.5 µs; Wu mantiene la superficie en 600 K hasta ~37 µs).
  Cota analítica: con T_s ≤ 1440 K la isoterma de 600 K no pasa de ~1.05 µm a 3 µs. Ec. 2.13 s_m = s − ∫v_m dt cuenta la recesión
  dos veces (debe ser θ0 − ∫v_m dt). ρ_m (promedio ~1743) sin valor numérico.
- Paso 6 (Ecs. 2.14–2.15): ρ_ref (C1); ṁ = ∫ρ_a/τ_quim supone liberación inmediata (Da → 0): punto de entrada del modelo nuevo.
- Paso 7 (Ecs. 2.16–2.20): ρ_m cambia de significado (en 2.11 es promedio, en 2.16 es fundido); 2.18 −σε(T⁴−T∞⁴) − ṁ C_m T.
- Paso 8 (Ecs. 2.21, 2.23–2.26): 2.23, 2.24 y 2.25 correctas; en 2.26 falta el cuadrado, 1/(s−θ)² (el término da W/m² en vez de W/m³);
  la fuente en volumen desaparece en 2.25.
- Paso 9 (Ec. 2.22): álgebra correcta; orientación ambigua; n1, n2 no reportados; singularidad cuando s − θ = 0 al empezar a fundir;
  piel de reacción δ_r = T_s²/(B_p G) ≈ 3 nm con k_a(1440) = 0.066 → ~3000 celdas uniformes en 2 µm. Error de ṁ ~ e^{Δx/(2δ_r)}.
- Paso 10 (Ecs. 2.27–2.29): 2.27 correcta (ΔT_s(1 s) = 195 K, coincide con Fig. 2.6); la validación usa ρ = 1914, c = 707.9,
  k = 0.2477 (distintas de la tabla); régimen de segundos y mm frente a µs y nm; Kemp con raíz, correcta; estado estacionario
  a/v² ≈ 11 µs nunca se alcanza en el pulso. Repite los escenarios 1 y 6 de Gatsonis et al. (2007).
- Paso 11 (Figs. 2.8–2.14): flujo máximo ~1.1e9 W/m², masa ~150–185 kg/(m²s) × 0.3 µs ≈ 30 µg en 6.75 cm² (lectura visual);
  recesión Fig. 2.10 ~0.08 µm; espesor fundido sobreestimado 3–4 veces; tendencias con la inductancia correctas (ζ ∝ 1/√L).

## Estrategia para los vacíos

Cada hallazgo es de un tipo: A error de escritura (se corrige), B dato sin anclar (lo cierra el bloque del material),
C física ausente (lo cierra el modelo nuevo de τ). Desde el Paso 4 cada fila lleva "Vacío: tipo ...", sin datos del material.
- `docs/03_fisica_material.md`: el bloque invariante del material y los relojes τ.
- `docs/04_acople.md`: tabla de vacíos → τ → dato del bloque → verificación, y el modelo de dos capas: (1) Wu corregido (C1–Cn)
  verificado contra sus figuras; (2) extensiones tipo C: balance de volátiles con τ_trans y Da, retardo de ablación, partículas.
  Prueba final con el APPT de Pisa (~22 µg por pulso). No subir datos de Pisa ni de Agüero sin permiso.

## Fuentes

- Wu et al. (2025), CC BY 4.0. PDF subido en la sesión original; capítulo 2 = páginas 33–50 del PDF.
- Drive, carpeta "Sarah Cabeza" (compartida por dfcoral): Gatsonis, Juric, Stechmann y Byrne (2007), AIAA 2007-5227
  ("Numerical Analysis of Teflon Ablation in Pulsed Plasma Thrusters.pdf", fuente con texto codificado: leer como imagen);
  marco teórico (docx) y presentación del bloque invariante.
- Agüero et al. (2025), IEPC-2025-184: APPT de Pisa, C0 = 15 µF, V0 = 1830 V (25.1 J), R_ext = 27 mΩ, L_ext = 250–349 nH,
  Isp ~700 s, I_bit ~155 µN·s, ~22 µg por pulso. Su ablación es ṁ ∝ μ0 I²/U_crit (Ec. 9), a reemplazar; su τ es un parámetro de
  difusión magnética, no el τ0 térmico.

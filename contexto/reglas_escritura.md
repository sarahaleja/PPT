# Reglas de escritura (trasladadas sin cambios desde CLAUDE.md)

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


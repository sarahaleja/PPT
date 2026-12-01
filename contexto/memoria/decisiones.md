# Decisiones metodológicas

Cada decisión con identificador D-n; los demás archivos la citan por identificador.

## D-1. Tipos de vacío y arquitectura de dos capas


Cada hallazgo es de un tipo: A error de escritura (se corrige), B dato sin anclar (lo cierra el bloque del material),
C física ausente (lo cierra el modelo nuevo de τ). Desde el Paso 4 cada fila lleva "Vacío: tipo ...", sin datos del material.
- `docs/03_fisica_material.md`: el bloque invariante del material y los relojes τ.
- `docs/04_acople.md`: tabla de vacíos → τ → dato del bloque → verificación, y el modelo de dos capas: (1) Wu corregido (C1–Cn)
  verificado contra sus figuras; (2) extensiones tipo C: balance de volátiles con τ_trans y Da, retardo de ablación, partículas.
  Prueba final con el APPT de Pisa (~22 µg por pulso). No subir datos de Pisa ni de Agüero sin permiso.


## D-2. Convenciones de simulación (Pasos 3 a 11)

Densidad de flujo 0.05|V_C I|/A_g (compatible con la Fig. 2.8, ver C2), R_r = 0, T_0 = 300 K, celdas de 8 nm, término convectivo con C_s = C_a(T_s) (C5). Motivo: Wu no reporta R_r ni la malla; son las elecciones documentadas en los Pasos 3, 4 y 9.

## D-3. Reorganización del repositorio

Ver `contexto/plan_reorganizacion.md`. Los documentos se parten por sección con `scripts/partir_docs.py` (bytes idénticos) y el HTML se verifica con `scripts/verificar.py`.

## D-4. Aislamiento de rutas de los subagentes (Claude Code 2.1.333)

No existe un campo de rutas por agente. Lo efectivo es: (a) `tools`, que decide qué herramientas tiene cada agente; (b) un hook
`PreToolUse` en el frontmatter del agente (`scripts/guardia_rutas.py`) que bloquea Edit, Write y NotebookEdit fuera de sus rutas
(probado de forma aislada: código 0 dentro, 2 fuera). Bash no queda restringido por rutas: en los agentes que lo tienen, la
restricción es solo por instrucciones y se comprueba después con `python3 scripts/verificar.py --rutas PATRON...`, que incluye
archivos nuevos y no rastreados. Fuente: documentación de subagentes consultada el 1 dic 2026.

## D-5. Valores y formato de `docs/03_fisica_material.md` (autorizados por Sarah, 1 dic 2026)

- τ0 sólido = 3a/C_L² = 1.90×10⁻¹³ s (calculado); τ0 fundido ≈ 7.6×10⁻¹³ s (inferido: a del sólido y C_s,f = C_L/2, que equivale
  a conservar el 19 % del módulo longitudinal). El 7.5×10⁻¹³ s del borrador correspondía al fundido, no al sólido.
- Cinética de Wu (A_p = 3.1e19 s⁻¹, B_p = 41 769 K) en todo el documento; Siegle y Madorsky quedan como pendientes (R·40 511 ≠ 347.3).
- D_v declarado de 10⁻¹¹ a 10⁻⁸ m²/s (inferido), con la caída de régimen explicada; Da se escribe con ρ_a y la velocidad local.
- D°_CC, D°_CF y ρ_c de la forma IV, del bloque de cálculos (PDF del bloque invariante), pasan a calculados; X_c y la difusividad
  del fundido de 1.06e-7 m²/s quedan pendientes porque no existen los cálculos 04 a 06.
- Formato: el documento explica el material con ecuaciones; cada sección tiene columnas "Ecuaciones" y "Valores, estado e
  interpretación", y cierra con "Síntesis" y "Vacío que cierra" (rótulo agregado a `scripts/md_a_html.py`).

## D-6. Planteamiento del profesor Coral para el acople (1 dic 2026, a discutir en la reunión del mismo día)

El acople debe terminar en $y(x,t) = X(x)~\Theta(t)$; la parte temporal contiene los dos regímenes a través de los τ, escrita como
una integral "de 0 a τ"; los τ entran en $A_p$ (es una frecuencia) y $Q_p$ (W/m³) es la puerta de la física del material.
Desarrollado en `docs/04_acople.md`, sección 4, con los dos caminos: en serie ($k_{ef} = k/(1+Da)$, pasos sucesivos) y en paralelo
(se suman frecuencias: canales C–C y C–F, o difusión y burbujas). Preguntas abiertas en la tabla final de esa sección; registrar
aquí lo que se decida en la reunión.

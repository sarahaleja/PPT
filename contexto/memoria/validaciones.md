# Validaciones

Cada verificación con identificador V-n: qué se comprobó, cómo y dónde está el resultado. Las interpretaciones están en los pasos.

| Id | Qué | Cómo | Resultado en |
|---|---|---|---|
| V-1 | Contenido y HTML sin cambios tras la reorganización | `python3 scripts/verificar.py` | `contexto/verificacion_referencia.json` |
| V-2 | Convergencia de malla de $T_s$, flujo másico y espesor | `simulaciones/paso9_malla.ipynb` | S9.3 |
| V-3 | Regla de la cadena de las Ecs. 2.23 y 2.24 | `simulaciones/paso8_transformacion.ipynb` (sympy) | S8.3 |
| V-4 | Espesor fundido con y sin término de flujo en la interfaz | `simulaciones/paso5_interfaz.ipynb` | S5.4 |
| V-5 | Masa por pulso e inductancia | `simulaciones/paso6_ablacion.ipynb`, `paso11_resultados.ipynb` | S6.6, S11.4 |

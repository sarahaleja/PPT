# Modelo de ablación por arco del PTFE — Wu et al. (2025), capítulo 2

Reconstrucción paso a paso del modelo de ablación por arco del PTFE de Wu et al. (2025),
*Numerical Simulation of Pulsed Plasma Thruster*, capítulo 2 (pp. 21–37). En cada paso se
registran las ecuaciones tal como las plantean los autores, sus supuestos, el tratamiento de
las fronteras y el estado de la verificación.

Ecuaciones originales: Wu, J. et al. (2025), Springer, https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Ecuaciones de partida** (izquierda): lo que plantean Wu et al. en ese paso, qué significa cada término y para qué sirve en el paso siguiente.
- **Estado y análisis** (derecha): supuestos, condiciones de frontera y verificación (algebraica, dimensional o numérica). El estado es Correcto, Ambiguo o Error. Si hay error, un enlace lleva a su corrección.

Al final de cada paso se indica el **resultado** y qué permite plantear en el **paso siguiente**.

**Secuencia:** Paso 0 (escenario y supuestos globales) → Paso 1 (propiedades del PTFE) → Paso 2 (fuente de calor) → Paso 3 (calentamiento sin fusión) → Paso 4 (cambio de fase) → Paso 5 (interfaz sólido-fundido) → Paso 6 (flujo másico y recesión) → Paso 7 (enfriamiento natural) → Paso 8 (transformación de coordenadas) → Paso 9 (malla) → Paso 10 (validación) → Paso 11 (resultados y consistencia)

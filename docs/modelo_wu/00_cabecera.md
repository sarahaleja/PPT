# Modelo de ablación por arco del PTFE: reconstrucción y evaluación crítica de Wu et al. (2025), capítulo 2

Este documento reconstruye el modelo de ablación por arco del PTFE presentado por Wu et al. (2025) en *Numerical Simulation of Pulsed Plasma Thruster*, capítulo 2 (pp. 21 a 37), y evalúa su consistencia matemática y física. El propósito no es enumerar defectos del trabajo original, sino establecer con precisión qué supone el modelo, qué puede reproducirse a partir de lo publicado y dónde se requiere física adicional. Esa base sirve después para construir un modelo de ablación anclado en las propiedades del material.

Cada paso corresponde a una etapa del modelo original. En la columna izquierda se presenta la formulación de Wu et al. tal como aparece en el texto, junto con la función que cumple en el modelo; en la derecha se evalúa esa formulación. Las afirmaciones de los autores se citan con su página; las reconstrucciones, cálculos y simulaciones son propios y se identifican como tales. Las simulaciones pueden ejecutarse en los notebooks enlazados en cada paso.

Cada observación lleva un identificador (S*n*.*k*) y una clasificación:

| Clasificación | Significado |
|---|---|
| Consistencia | la formulación es matemática y físicamente coherente |
| Supuesto explícito | simplificación declarada por los autores |
| Supuesto implícito | simplificación que el modelo adopta sin declararla |
| Información insuficiente | falta un dato o una definición necesaria para reproducir el modelo |
| Limitación física | fenómeno que el modelo no representa; su relevancia depende del dominio de aplicación |
| Inconsistencia matemática | la expresión publicada contradice otra expresión o su propia derivación |
| Inconsistencia física | la formulación viola un principio físico, como la conservación de la energía |
| Pendiente de verificación | interpretación con evidencia a favor que aún no puede confirmarse |

Las inconsistencias se corrigen o se proponen correcciones en el documento de correcciones (C1, C2, ...). Ecuaciones originales: Wu, J. et al. (2025), Springer, https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).

---


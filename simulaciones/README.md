# Simulaciones

Notebooks de verificación numérica asociados a los pasos del modelo. Cada uno se abre y se ejecuta en Google Colab desde el botón "Ver simulación" del paso correspondiente.

| Notebook | Paso | Qué verifica |
|---|---|---|
| [`paso1_propiedades.ipynb`](paso1_propiedades.ipynb) | Paso 1, propiedades del PTFE | Saltos en la fusión, fundido fuera del rango medido, densidad de referencia, absorción en volumen y cinética |
| [`paso2_fuente.ipynb`](paso2_fuente.ipynb) | Paso 2, fuente de calor | Descarga RLC, lecturas del flujo de calor frente a la Fig. 2.8, balance de energía y efecto de la inductancia |
| [`paso3_calentamiento.ipynb`](paso3_calentamiento.ipynb) | Paso 3, calentamiento sin fusión | Tiempo hasta 600 K, sensibilidad a R_r, energía contada dos veces y perfil al empezar la fusión |

Scripts de apoyo:

- `propiedades_wu.py`: funciones de la Tabla 2.1.
- `circuito_wu.py`: circuito RLC de la Tabla 2.1.
- `etapa1_wu.py`: simulación de la etapa 1.

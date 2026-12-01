# Simulaciones

Notebooks de verificación numérica asociados a los pasos del modelo. Cada uno se abre y se ejecuta en Google Colab desde el botón "Ver simulación" del paso correspondiente.

| Notebook | Paso | Qué verifica |
|---|---|---|
| [`paso1_propiedades.ipynb`](paso1_propiedades.ipynb) | Paso 1, propiedades del PTFE | Saltos en la fusión, fundido fuera del rango medido, densidad de referencia, absorción en volumen y cinética |
| [`paso2_fuente.ipynb`](paso2_fuente.ipynb) | Paso 2, fuente de calor | Descarga RLC, lecturas del flujo de calor frente a la Fig. 2.8, balance de energía y efecto de la inductancia |
| [`paso3_calentamiento.ipynb`](paso3_calentamiento.ipynb) | Paso 3, calentamiento sin fusión | Tiempo hasta 600 K, sensibilidad a R_r, energía contada dos veces y perfil al empezar la fusión |
| [`paso4_cambio_fase.ipynb`](paso4_cambio_fase.ipynb) | Paso 4, cambio de fase | Constante de los gases por unidad de masa, magnitud del sumidero de despolimerización y efecto del término convectivo de la Ec. 2.10 |
| [`paso5_interfaz.ipynb`](paso5_interfaz.ipynb) | Paso 5, frente de fusión | Cota de conducción, espesor fundido con y sin el flujo del arco en la interfaz frente a la Fig. 2.10, energía contada dos veces y doble recesión |
| [`paso6_ablacion.ipynb`](paso6_ablacion.ipynb) | Paso 6, ablación y recesión | Coherencia entre las Figs. 2.8 y 2.10, masa por pulso, recesión con dos densidades y fracción en el primer ciclo |
| [`paso7_enfriamiento.ipynb`](paso7_enfriamiento.ipynb) | Paso 7, enfriamiento natural | Tiempo de reacción frente a la temperatura, ablación después de la descarga y resolidificación |
| [`paso8_transformacion.ipynb`](paso8_transformacion.ipynb) | Paso 8, transformación de coordenadas | Derivación simbólica de las Ecs. 2.23 a 2.26 y unidades del factor difusivo |
| [`paso9_malla.ipynb`](paso9_malla.ipynb) | Paso 9, malla | Serie geométrica, espesor de la capa de reacción y sensibilidad de T_s y del flujo másico a la malla |
| [`paso10_validacion.ipynb`](paso10_validacion.ipynb) | Paso 10, validación | Solución del pulso rectangular, entalpía implícita en la Fig. 2.7 y tiempo para el régimen estacionario |
| [`paso11_resultados.ipynb`](paso11_resultados.ipynb) | Paso 11, resultados | Inductancias del estudio paramétrico y tendencias de las Figs. 2.13 y 2.14 con la masa por pulso |

Scripts de apoyo:

- `propiedades_wu.py`: funciones de la Tabla 2.1.
- `circuito_wu.py`: circuito RLC de la Tabla 2.1.
- `etapa1_wu.py`: simulación de la etapa 1.
- `ablacion_wu.py`: simulador único de las tres etapas (método de entalpía), con interruptores para los términos de las Ecs. 2.10 y 2.11; se reutiliza en los Pasos 6 y 7.

## Paso 9: Malla

**Objetivo:** analizar la discretización de los dominios transformados y evaluar si la malla puede resolver las escalas espaciales del problema.

**Referencia en el modelo original:** sección 2.2.1, Ec. 2.22 y Fig. 2.5 (p. 28).

La malla debe resolver la escala espacial más pequeña del problema. En el sólido es la longitud de difusión térmica de un pulso, del orden de 1 µm (S0.2). En el fundido es la capa de reacción: con la energía de activación de la Tabla 2.1, la despolimerización disminuye un factor $e$ cuando la temperatura baja $T^2/B_p \approx$ 50 K (S4.6), y esa disminución ocurre en pocos nanómetros cuando el gradiente superficial es el que impone el flujo del arco.

![Malla geométrica del sólido y uniforme del fundido frente a la capa de reacción](../animaciones/paso9_malla.svg)

### Discretización de los dominios transformados

#### Formulación original

Wu et al. indican que "a geometric progression technique is used to mesh the solid PTFE region, and a uniform step size is used to mesh the molten region near the ablated surface where there is a large temperature gradient", con $n_1$ celdas en el fundido, $n_2$ en el sólido y razón $q$ = 1.05 (p. 28):

$$\begin{aligned} & n_1 \Delta\eta = 1 \qquad \qquad \text{(Ec. 2.22)} \\ & \Delta\xi_m + q\Delta\xi_m + \cdots + q^{n_2-1}\Delta\xi_m = 1 \end{aligned}$$

donde $\Delta\eta$ es el paso del fundido y $\Delta\xi_m = (1-q)/(1-q^{n_2})$ "is the minimum mesh step size for the solid region" (p. 28).

*Función en el modelo.* Determina la resolución espacial con que se calculan la temperatura superficial y el flujo másico.

#### Evaluación

**Clasificación: Información insuficiente**

**S9.1 · Suma de la serie geométrica (consistencia matemática)**

*Paso 1.* La suma de los $n_2$ términos es

$$\Delta\xi_m \frac{1 - q^{n_2}}{1 - q} = 1$$

*Paso 2.* Despejando el primer término se obtiene la expresión del texto:

$$\Delta\xi_m = \frac{1-q}{1-q^{n_2}}$$

**S9.2 · Número de celdas y orientación de la progresión (información insuficiente)**

Los valores de $n_1$ y $n_2$ no se reportan, ni la longitud de la barra (S0.2), de modo que el tamaño físico de las celdas no puede reconstruirse. La Ec. 2.22 tampoco indica en qué extremo del sólido se encuentra la celda mínima; si la serie se ordena desde $\xi = 0$, como sugiere su escritura, la celda más fina queda en la cola, donde el gradiente es nulo, y la más gruesa en la interfaz. La intención declarada, refinar donde el gradiente es grande, exige la ordenación inversa, lo que es una inferencia mía. Para una barra de 1 cm y la celda mínima en la interfaz:

| $n_2$ | Celda mínima del sólido | Celda máxima |
|---|---|---|
| 100 | 3.8 µm | 0.48 mm |
| 200 | 29 nm | 0.48 mm |
| 246 | 3.1 nm | 0.48 mm |

Con la ordenación literal, con la celda mínima en la cola, la celda junto a la interfaz tendría 0.48 mm, mucho mayor que toda la región calentada.

**S9.3 · Resolución de la capa de reacción (pendiente de verificación)**

*Fundamento físico.* El espesor de la capa de reacción se estima con la variación de temperatura que reduce la tasa de Arrhenius un factor $e$ y el gradiente superficial que impone el flujo del arco, $G \approx I_0/k_a$.

*Paso 1.* Con $I_0 \approx 1.1\times10^{9}$ W/m² (Fig. 2.8, lectura visual) y $k_a(1440)$ = 0.066 W/(m·K):

$$G \approx \frac{1.1\times10^{9}}{0.066} = 1.7\times10^{10}~\text{K/m}$$

*Paso 2.* El espesor de la capa de reacción es

$$\delta_r = \frac{T_s^2}{B_p~G} = \frac{(1440)^2}{(41~769)(1.7\times10^{10})} \approx 3~\text{nm}$$

*Paso 3.* Para resolver esa capa con una malla uniforme en un fundido de 2 µm se requieren del orden de $2~\mu\text{m}/3~\text{nm} \approx$ 700 celdas, y varias más por espesor de capa para una solución precisa.

*Evaluación cuantitativa.* Simulé los primeros 2 µs, con el término convectivo de la Ec. 2.10 y la Ec. 2.11 corregida, en mallas uniformes de distinto tamaño:

| Celda | $T_s$ máxima | Flujo másico máximo | Espesor fundido a 2 µs |
|---|---|---|---|
| 80 nm | 1368 K | 150 kg/(m²·s) | 0.365 µm |
| 40 nm | 1405 K | 164 kg/(m²·s) | 0.360 µm |
| 20 nm | 1437 K | 160 kg/(m²·s) | 0.340 µm |
| 8 nm | 1470 K | 156 kg/(m²·s) | 0.339 µm |
| 4 nm | 1483 K | 155 kg/(m²·s) | 0.340 µm |

El flujo másico y el espesor fundido varían menos del 10 % entre 80 y 4 nm: el flujo másico está regulado por el balance de energía de la superficie, que fija cuánta energía se invierte en la reacción y en el término convectivo, y no por el valor local de la temperatura. La temperatura superficial máxima, en cambio, aumenta 115 K al refinar la malla y no ha convergido con celdas de 4 nm (1491 K con 2 nm, S4.10): una celda gruesa promedia la temperatura sobre una región mayor que la capa de reacción. Con celdas de 20 nm, unas 100 en un fundido de 2 µm, se obtiene 1437 K, el valor que reportan Wu et al. (1439 K, p. 31). La coincidencia es compatible con una malla de ese orden en el cálculo original, pero no lo demuestra.

*Implicaciones sobre el modelo.* La temperatura superficial máxima que reportan los autores depende de la resolución de la capa de reacción y no puede compararse con otras simulaciones sin conocer $n_1$. El flujo másico y el espesor fundido son robustos frente a la malla. En cualquier extensión del modelo que dependa de la temperatura superficial, como una liberación de volátiles controlada por la temperatura, la malla del fundido debe resolver escalas de nanómetros.

Vacío: tipo B

[Ver corrección C10](02_correcciones.md#c10)

[Ver simulación del Paso 9](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso9_malla.ipynb)

> **Síntesis del paso 9:** la suma de la serie geométrica de la Ec. 2.22 es correcta, pero el número de celdas, la longitud de la barra y la orientación de la progresión no se reportan, de modo que la resolución de la malla original no puede reconstruirse. La capa de reacción del fundido mide unos 3 nm. La temperatura superficial máxima depende fuertemente del tamaño de celda, y el valor reportado de 1439 K corresponde en mi simulación a celdas de unos 20 nm; el flujo másico y el espesor fundido apenas dependen de ella.
>
> **Implicación para el paso siguiente:** con el método numérico examinado, el paso siguiente analiza la validación con que los autores sustentan su código (Ecs. 2.27 a 2.29).

---


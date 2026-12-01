## Paso 7: Enfriamiento natural

**Objetivo:** analizar la formulación de la etapa posterior a la descarga, en la que el material se enfría, el fundido resolidifica y, según los autores, continúa la ablación.

**Referencia en el modelo original:** sección 2.1.3, Ecs. 2.16 a 2.20 (pp. 26 y 27) y Fig. 2.4; resultados en las Figs. 2.9 y 2.10 (pp. 33 y 34).

Wu et al. describen la etapa así: "After the PPT discharge ends, there is no more energy transferred to the surface of the propellant, and the heat flux I0 is zero. When the propellant temperature is higher than 600 K, the molten propellant still maintains a high temperature, and the propellant is in the ablation lag stage" (p. 26). Las ecuaciones de la etapa "is obtained by ignoring the terms of the external and internal heat sources in the heat conduction equation and various boundary conditions for the second stage" (p. 26). La representación siguiente muestra el tiempo característico de la despolimerización en el intervalo de temperaturas de la etapa:

![Tiempo característico de la despolimerización frente a la duración del enfriamiento](../animaciones/paso7_retardo.svg)

### Conducción durante el enfriamiento

#### Formulación original

$$\rho_m(T) C_m(T) \frac{\partial T_m}{\partial t} = \frac{\partial}{\partial x}\left(k_m(T) \frac{\partial T_m}{\partial x}\right) + Q_m(x,t) \qquad \text{(Ec. 2.16)}$$

$$\rho_s(T) C_s(T) \frac{\partial T_s}{\partial t} = \frac{\partial}{\partial x}\left(k_s(T) \frac{\partial T_s}{\partial x}\right) \qquad \text{(Ec. 2.17)}$$

La Ec. 2.16 se aplica al fundido y la Ec. 2.17 al sólido; en el original, el denominador de la derivada espacial externa aparece impreso como $\partial_x$.

*Función en el modelo.* Determinan el campo de temperatura después de la descarga, del que dependen la resolidificación y la ablación posterior.

#### Evaluación

**Clasificación: Información insuficiente**

**S7.1 · Subíndices que cambian de significado (información insuficiente)**

Las Ecs. 2.16 y 2.17 reutilizan subíndices que en las etapas anteriores designan otras magnitudes:

| Símbolo | Significado en las Ecs. 2.1 a 2.15 | Significado en las Ecs. 2.16 a 2.20 |
|---|---|---|
| $\rho_m$ | densidad promedio de sólido y fundido a $T_m$ (Ec. 2.11) | densidad del fundido |
| $T_s$ | temperatura de la superficie (Ecs. 2.4 y 2.10) | temperatura del sólido |
| $C_s$ | calor específico del término convectivo, sin definir (Ec. 2.10) | calor específico del sólido |
| fundido | subíndice $a$ | subíndice $m$ |
| sólido | subíndice $c$ | subíndice $s$ |

Las ecuaciones son, por su forma, las Ecs. 2.3 y 2.7 sin fuentes externas, y no hay razón física para el cambio de notación. La ambigüedad tiene una consecuencia: si $C_s$ designa al sólido también en la Ec. 2.10, el término convectivo debería evaluarse con $C_c(T_s)$, mayor que $C_a(T_s)$ en un 50 % a 1440 K. La Ec. 2.18, que escribe el mismo término con $C_m$, el calor específico del fundido, respalda la elección de C5.

**S7.2 · Fuente interna conservada (información insuficiente)**

El texto anuncia que se ignoran las fuentes internas, pero la Ec. 2.16 conserva $Q_m(x,t)$, que no se define. Por coherencia con la Ec. 2.18, que retira la energía de la masa ablacionada, $Q_m$ debe ser el sumidero de despolimerización $Q_p$ de la Ec. 2.8 (es una inferencia mía), y la fuente que se ignora es la absorción del flujo del arco, nula porque $I_0 = 0$.

Vacío: tipo A

[Ver corrección C8](02_correcciones.md#c8)

### Condiciones de frontera durante el enfriamiento

#### Formulación original

$$-k_m(T) \left.\frac{\partial T_m}{\partial x}\right|_{x=s} = -\sigma\varepsilon\left(T^4 - T_\infty^4\right) - \dot m~C_m(T)~T \qquad \text{(Ec. 2.18)}$$

$$-k_s(T) \left.\frac{\partial T_s}{\partial x}\right|_{x=s} = -\sigma\varepsilon\left(T^4 - T_\infty^4\right) \qquad \text{(Ec. 2.19)}$$

$$-k_s(T) \left.\frac{\partial T_s}{\partial x}\right|_{x=0} = 0 \qquad \text{(Ec. 2.20)}$$

La Ec. 2.18 rige mientras la superficie está fundida y la Ec. 2.19 cuando ha resolidificado. La Fig. 2.4 (p. 27) añade la condición de Stefan en la interfaz, sin el término de flujo del arco.

*Función en el modelo.* Cierran el problema térmico después de la descarga.

#### Evaluación

**Clasificación: Consistencia, con la convención de signos de C3**

**S7.3 · Estructura de las condiciones (consistencia)**

Las Ecs. 2.18 y 2.19 son la Ec. 2.10 y la Ec. 2.4 sin el flujo del arco; la radiación se escribe ahora como intercambio con un entorno a $T_\infty$, cuyo valor no se reporta. A 600 K la emisión es de 6.8×10³ W/m² (S3.6), de modo que $T_\infty$ no influye en la escala de decenas de microsegundos. El miembro izquierdo conserva el signo de la Ec. 2.4: los dos miembros son negativos en la profundidad $z = s - x$, en la que la ecuación es correcta, y en la convención de la Fig. 2.4 el calor que entra es $+k~\partial T/\partial x$ (C3). La Ec. 2.20 es la Ec. 2.5.

**S7.4 · Condición de Stefan de la etapa (consistencia)**

La condición de la interfaz de la Fig. 2.4 no incluye el flujo del arco, como corresponde a $I_0 = 0$. En esta etapa la formulación de la interfaz coincide, por lo tanto, con la corregida en C6; el término de flujo de la Ec. 2.11 solo actúa durante la descarga, que es cuando determina el espesor fundido (S5.4).

Vacío: tipo A (signo); tipo B ($T_\infty$)

### Ablación después de la descarga

#### Formulación original

Wu et al. atribuyen a esta etapa la "ablation lag" (p. 26) y concluyen que la oscilación de la descarga "causes ablation lag and increases propellant consumption" (p. 34). A 15 µs, al terminar la descarga, la superficie "remains at a high temperature of 700 K, and the PTFE propellant at a depth of approximately 1.6 μm is still in the molten state" (p. 33).

*Función en el modelo.* Es la base de la interpretación de los autores sobre la baja eficiencia de utilización del propelente.

#### Evaluación

**Clasificación: Limitación física**

**S7.5 · La cinética del modelo no produce ablación después de la descarga (limitación física)**

*Fundamento físico.* En el modelo, la única vía de pérdida de masa es la despolimerización de la Ec. 2.15, cuyo tiempo característico local es $\tau = 1/(A_p e^{-B_p/T})$.

*Demostración.*

*Paso 1.* Con los parámetros de la Tabla 2.1, el tiempo característico a la temperatura superficial que los autores reportan a 15 µs es

$$\tau(700~\text{K}) = \frac{1}{(3.1\times10^{19})~e^{-41~769/700}} = 2.6\times10^{6}~\text{s}$$

*Paso 2.* El tiempo disponible antes de la resolidificación es de unos 30 µs (Fig. 2.10, lectura visual). La fracción de material que reacciona en ese intervalo es del orden de

$$\frac{30\times10^{-6}}{2.6\times10^{6}} \approx 10^{-11}$$

*Paso 3.* Para que el tiempo característico baje a la escala del enfriamiento, del orden de 10 µs, la temperatura debería superar unos 1250 K, que la superficie solo alcanza durante los primeros microsegundos de la descarga (Fig. 2.9).

*Evaluación cuantitativa.* En mi simulación con las Ecs. 2.10 y 2.11 impresas, la superficie está a 777 K a 15 µs, el 4 % de la masa total se ablaciona después de 4 µs y la fracción posterior a 15 µs es de 2×10⁻¹⁰. La ablación que el modelo produce es simultánea con la descarga, no posterior.

*Origen de la discrepancia.* El "ablation lag" de la literatura sobre PPT se refiere a la masa que abandona el propelente después del pulso a baja velocidad, en forma de vapor tardío o de partículas. El modelo representa la temperatura del fundido que podría originarla, pero no contiene ningún mecanismo que la convierta en pérdida de masa a 700 K: la emisión de partículas se menciona en el texto (p. 33) y no se modela (S0.10).

*Implicaciones sobre el modelo.* La conclusión de los autores sobre la ablación tardía se apoya en el espesor fundido y no en la masa que calcula el modelo. El espesor, además, está sobreestimado por el término de flujo en la interfaz (S5.4). La ablación posterior a la descarga es física ausente en la formulación.

Vacío: tipo C

[Ver simulación del Paso 7](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso7_enfriamiento.ipynb)

> **Síntesis del paso 7:** las ecuaciones del enfriamiento (Ecs. 2.16 a 2.20) son las de la etapa de cambio de fase sin el flujo del arco y tienen la estructura correcta, con la convención de signos de C3, un sumidero $Q_m$ sin definir y subíndices que cambian de significado respecto de las etapas anteriores. La condición de Stefan de la Fig. 2.4 ya no incluye el flujo del arco. La cinética de la Tabla 2.1 no produce pérdida de masa apreciable por debajo de unos 1000 K, de modo que el modelo no contiene la ablación tardía que los autores atribuyen a esta etapa: esa ablación requiere un mecanismo adicional.
>
> **Implicación para el paso siguiente:** con las tres etapas formuladas, el paso siguiente examina la transformación de coordenadas con que los autores resuelven las fronteras móviles (Ecs. 2.21 y 2.23 a 2.26).

---


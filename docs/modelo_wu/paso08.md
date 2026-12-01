## Paso 8: Transformación de coordenadas

**Objetivo:** verificar la transformación con que Wu et al. fijan las fronteras móviles en dominios de extensión unitaria y las ecuaciones de conducción transformadas.

**Referencia en el modelo original:** sección 2.2.1, Ecs. 2.21 y 2.23 a 2.26 (pp. 27 a 29). Transforma las ecuaciones del sólido y del fundido de los Pasos 3 y 4 (calentamiento sin fusión, Ecs. 2.1 a 2.5; cambio de fase, Ecs. 2.6 a 2.10).

La superficie $s(t)$ retrocede y la interfaz $\theta(t)$ se desplaza; en coordenadas fijas, ambos dominios cambian de tamaño durante el cálculo. La transformación los lleva a intervalos fijos, al precio de introducir términos convectivos que representan el movimiento de las fronteras. Wu et al. la justifican así: "To adapt to the situation of moving interfaces, coordinate transformation is needed in the solution for PTFE ablation" (p. 27).

### Cambio de variables

#### Formulación original

$$\tau = t, \qquad \xi = \frac{x}{\theta(t)}, \qquad \eta = \frac{x - \theta(t)}{s(t) - \theta(t)} \qquad \text{(Ec. 2.21)}$$

| Variable | Dominio | Qué representa |
|---|---|---|
| $\xi$ | de 0 (cola) a 1 (interfaz) | posición normalizada en el sólido |
| $\eta$ | de 0 (interfaz) a 1 (superficie) | posición normalizada en el fundido |
| $\theta(t)$ | no aplica | posición de la interfaz, denotada $s_m$ en las Ecs. 2.6 a 2.13 |

![La Ec. 2.26 escribe el factor del término difusivo sin el cuadrado](../animaciones/paso8_error_factor.svg)

*Función en el modelo.* Transforma dos dominios de longitud variable en intervalos fijos sobre los que se define la malla (Paso 9, malla, Ec. 2.22).

#### Evaluación

**Clasificación: Consistencia; información insuficiente**

**S8.1 · Definición de la transformación (consistencia)**

Las tres relaciones son biunívocas mientras $0 < \theta < s$ y llevan la cola, la interfaz y la superficie a $\xi = 0$, $\xi = 1 \equiv \eta = 0$ y $\eta = 1$, como indica el texto (p. 28). El símbolo $\theta$ designa la misma interfaz que $s_m$; el cambio de notación no se declara.

**S8.2 · Transformación indefinida en los cambios de etapa (información insuficiente)**

*Fundamento físico.* La variable $\eta$ está definida solo si el fundido tiene espesor no nulo, $s - \theta > 0$.

*Paso 1.* Al comenzar la fusión, la interfaz nace en la superficie:

$$s(t_0) - \theta(t_0) = 0$$

*Paso 2.* En ese instante $\eta$ no está definida y los coeficientes de la ecuación transformada del fundido, proporcionales a $1/(s-\theta)$ y $1/(s-\theta)^2$, divergen. Lo mismo ocurre al terminar la resolidificación.

*Implicaciones sobre el modelo.* El método requiere un espesor fundido inicial finito o un tratamiento especial de los instantes de transición, y el texto no describe ninguno de los dos. Durante la etapa 1 tampoco se indica la normalización del sólido, puesto que $\theta$ no existe todavía; la elección natural es $\xi = x/s$, lo que es una inferencia mía.

Vacío: tipo B

### Regla de la cadena

#### Formulación original

$$\frac{\partial}{\partial x} = \frac{1}{\theta}\frac{\partial}{\partial \xi}, \qquad \frac{\partial}{\partial t} = \frac{\partial}{\partial \tau} - \frac{\xi \dot\theta}{\theta}\frac{\partial}{\partial \xi} \qquad \text{(Ec. 2.23)}$$

$$\frac{\partial}{\partial x} = \frac{1}{s-\theta}\frac{\partial}{\partial \eta}, \qquad \frac{\partial}{\partial t} = \frac{\partial}{\partial \tau} - \frac{(1-\eta)\dot\theta + \eta\dot s}{s-\theta}\frac{\partial}{\partial \eta} \qquad \text{(Ec. 2.24)}$$

*Función en el modelo.* Expresa las derivadas de las ecuaciones de conducción en las variables transformadas.

#### Evaluación

**Clasificación: Consistencia**

**S8.3 · Derivadas de la transformación (consistencia matemática)**

Derivé simbólicamente las variables de la Ec. 2.21 (notebook del Paso 8):

| Derivada | Resultado | Coincide con |
|---|---|---|
| $\partial \xi/\partial x$ | $1/\theta$ | Ec. 2.23 |
| $\partial \xi/\partial t$ | $-\xi\dot\theta/\theta$ | Ec. 2.23 |
| $\partial \eta/\partial x$ | $1/(s-\theta)$ | Ec. 2.24 |
| $\partial \eta/\partial t$ | $-\left[(1-\eta)\dot\theta + \eta\dot s\right]/(s-\theta)$ | Ec. 2.24 |

Las Ecs. 2.23 y 2.24 son correctas.

### Ecuaciones de conducción transformadas

#### Formulación original

$$\begin{aligned} \rho_s C_s \frac{\partial T_s}{\partial \tau} = {} & \frac{1}{\theta^2}\frac{\partial}{\partial \xi}\left(k_s \frac{\partial T_s}{\partial \xi}\right) \\ & + \rho_s C_s \frac{\xi\dot\theta}{\theta}\frac{\partial T_s}{\partial \xi} \qquad \text{(Ec. 2.25)} \end{aligned}$$

$$\begin{aligned} \rho_m C_m \frac{\partial T_m}{\partial \tau} = {} & \left(\frac{1}{s-\theta}\right)\frac{\partial}{\partial \eta}\left(k_m \frac{\partial T_m}{\partial \eta}\right) \\ & + \rho_m C_m \frac{(1-\eta)\dot\theta + \eta\dot s}{s-\theta}\frac{\partial T_m}{\partial \eta} + Q(\eta,\tau) \qquad \text{(Ec. 2.26)} \end{aligned}$$

*Función en el modelo.* Son las ecuaciones que se discretizan y resuelven numéricamente.

#### Evaluación

**Clasificación: Inconsistencia matemática**

**S8.4 · Ecuación del sólido (consistencia, con la fuente en volumen omitida)**

Sustituyendo la Ec. 2.23 en la Ec. 2.3 se obtiene la Ec. 2.25: el término difusivo adquiere el factor $1/\theta^2$ y el término temporal genera el término convectivo con signo positivo al pasarlo al miembro derecho. La Ec. 2.25 no contiene, sin embargo, la generación volumétrica de la Ec. 2.3. La omisión coincide con la opción A de C4 y su efecto numérico es despreciable (S3.3), pero la ecuación transformada no es la transformada de la Ec. 2.3 tal como está escrita.

**S8.5 · Falta el cuadrado en el factor difusivo de la Ec. 2.26 (inconsistencia matemática)**

*Demostración.*

*Paso 1.* Con la Ec. 2.24, la derivada espacial se transforma con el factor $1/(s-\theta)$:

$$\frac{\partial T}{\partial x} = \frac{1}{s-\theta}\frac{\partial T}{\partial \eta}$$

*Paso 2.* El término difusivo contiene dos derivadas espaciales, de modo que el factor aparece dos veces:

$$\frac{\partial}{\partial x}\left(k \frac{\partial T}{\partial x}\right) = \frac{1}{(s-\theta)^2}\frac{\partial}{\partial \eta}\left(k \frac{\partial T}{\partial \eta}\right)$$

*Paso 3.* Con el factor impreso, $1/(s-\theta)$, las unidades del término son

$$\left[\frac{1}{s-\theta}\frac{\partial}{\partial \eta}\left(k \frac{\partial T}{\partial \eta}\right)\right] = \frac{1}{\text{m}} \cdot \frac{\text{W}}{\text{m K}} \cdot \text{K} = \frac{\text{W}}{\text{m}^2}$$

mientras que el miembro izquierdo tiene unidades de W/m³, porque $\eta$ es adimensional.

*Paso 4.* La ecuación del sólido sí lleva el cuadrado ($1/\theta^2$, Ec. 2.25), lo que confirma que se trata de un error de escritura en la Ec. 2.26.

*Implicaciones sobre el modelo.* Ninguna de carácter numérico si el código empleó el factor correcto, como sugiere que las temperaturas del fundido sean físicas. Con el factor impreso, la difusión en una capa de 1 µm quedaría multiplicada por $10^{-6}$ y la superficie no conduciría calor hacia el interior. La fuente $Q(\eta,\tau)$ no se define; por coherencia con la Ec. 2.7 debe ser $Q_p$, y la generación volumétrica del fundido también se omite.

Vacío: tipo A

[Ver corrección C9](02_correcciones.md#c9)

[Ver simulación del Paso 8](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso8_transformacion.ipynb)

> **Síntesis del paso 8:** la transformación de coordenadas (Ec. 2.21) y la regla de la cadena (Ecs. 2.23 y 2.24) son correctas, y la ecuación transformada del sólido (Ec. 2.25) también, salvo la omisión de la generación volumétrica. La ecuación del fundido (Ec. 2.26) carece del cuadrado en el factor difusivo, lo que la hace dimensionalmente inhomogénea. La transformación no está definida cuando el espesor fundido es nulo, al comenzar la fusión y al terminar la resolidificación, y el texto no indica cómo se resuelven esos instantes.
>
> **Implicación para el paso siguiente:** con las ecuaciones expresadas en intervalos fijos, el paso siguiente examina la malla con que se discretizan y su capacidad de resolver la capa de reacción (Ec. 2.22).

---


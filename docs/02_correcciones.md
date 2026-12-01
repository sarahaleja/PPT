# Correcciones al modelo de Wu et al. (2025), capítulo 2

Cada corrección corresponde a una fila con estado Error, o a una fila Ambigua para la que propongo un ajuste, en
[`01_modelo_wu.md`](01_modelo_wu.md). En cada una indico qué plantea Wu, por qué está mal y
cuál es la forma corregida.

---

<a id="c1"></a>

## C1: Densidad de referencia (corrección propuesta)

**Viene de:** Paso 1, fila "Densidad de referencia" (Tabla 2.1 y Ec. 2.14).

### Dos valores para la misma densidad

#### Planteamiento de Wu

La Tabla 2.1 da dos densidades para el PTFE sólido a 298 K:

| Fuente en la tabla | Valor a 298 K |
|---|---|
| $\rho_{ref}$, "densidad de referencia a $T_c$ = 298 K" | 1933 kg/m³ |
| $\rho_c(T)$ evaluada en 298 K | 2168 kg/m³ |

La velocidad de recesión usa la primera (Ec. 2.14):

$$v = -\frac{\dot m}{\rho_{ref}}$$

#### Corrección

La recesión convierte masa ablacionada en longitud de barra consumida. Esa longitud se mide sobre el sólido sin calentar, así que la densidad que corresponde es la del sólido a la temperatura inicial $T_0$ = 298 K, que la propia tabla da como $\rho_c(T_0)$:

$$v = -\frac{\dot m}{\rho_c(T_0)}, \qquad \rho_c(298\ \text{K}) = 2168\ \text{kg/m}^3$$

Es la misma definición que da el modelo del que Wu parte (Gatsonis et al., 2007, p. 7): la densidad de referencia es la del PTFE inicial, antes de calentarse, y se usa en lugar de la densidad de la superficie porque esta daría velocidades de recesión erróneas cuando se desprecia la dilatación térmica.

Así el modelo usa una sola densidad para el sólido.

*Alcance.* La corrección solo cambia la velocidad de recesión y el retroceso de la superficie; la masa ablacionada por pulso no cambia, porque se calcula con la densidad del fundido (Ec. 2.15). Queda como propuesta mientras no se conozca de dónde sale el valor de 1933 kg/m³, que Wu usa igual en los capítulos 3 y 5. Con la corrección, la recesión calculada baja un 11 % respecto a la de Wu (1933/2168 = 0.89).

> **Resultado de C1:** propongo reemplazar $\rho_{ref}$ por $\rho_c(T_0)$ = 2168 kg/m³.
>
> **Con este resultado →** la recesión del Paso 6 (flujo másico y recesión, Ecs. 2.14 a 2.15) se calcula con la densidad corregida.


---

<a id="c2"></a>

## C2: Flujo de calor a la superficie (corrección propuesta)

**Viene de:** Paso 2, fila "Flujo de calor a la superficie" (p. 30, Fig. 2.8).

### Energía que recibe la superficie

#### Planteamiento de Wu

$$I_0 = \frac{0.05~V(t)~I(t)}{A_g}$$

$V(t)$ no está definido. La Fig. 2.8 se reproduce con el voltaje del condensador y el valor absoluto, $I_0 = 0.05~|V_C I|/A_g$. Con esa lectura la superficie recibe 1.23 J de los 13.5 J almacenados: el 9.1 %, no el 5 % que Wu declara, porque el valor absoluto cuenta como energía del arco la que vuelve al condensador.

#### Corrección

Para que la superficie reciba el 5 % de la energía que se disipa en la descarga, el flujo tiene que construirse con la potencia disipada, que en el RLC es la de la resistencia:

$$I_0(t) = \frac{0.05~I(t)^2 R_{eq}}{A_g}$$

| Lectura | Energía a la superficie | Fracción de $E_0$ |
|---|---|---|
| $0.05~\lvert V_C I\rvert/A_g$ (Wu, reconstruida) | 1.23 J | 9.1 % |
| $0.05~\max(V_C I, 0)/A_g$ (anular los tramos negativos) | 0.95 J | 7.0 % |
| $0.05~I^2 R_{eq}/A_g$ (propuesta) | 0.675 J | 5.0 % |

Con la corrección el máximo del flujo baja a 5.7×10⁸ W/m² y ocurre en el máximo de corriente (1.1 µs), en lugar de 1.14×10⁹ W/m² a 0.61 µs.

*Alcance.* La corrección hace consistente el balance de energía con el 5 % que el propio Wu declara, pero no resuelve qué fracción de la energía llega realmente a la superficie: ese 5 % sigue siendo un dato de otro propulsor (Alexeev et al., 2003). Queda como propuesta mientras no se confirme qué voltaje usaron los autores.

> **Resultado de C2:** propongo $I_0 = 0.05~I^2 R_{eq}/A_g$, que entrega a la superficie exactamente el 5 % de la energía disipada.
>
> **Con este resultado →** la etapa de calentamiento (Paso 3, Ecs. 2.1 a 2.5) y la de cambio de fase (Paso 4, Ecs. 2.6 a 2.10) se pueden calcular con un flujo de calor consistente con su propia fracción de energía.


---

<a id="c3"></a>

## C3: Convención de signos del eje

**Viene de:** Paso 3, filas "Absorción en volumen" y "Condición en la superficie" (Ecs. 2.1 y 2.4). La misma corrección se aplica a las Ecs. 2.10, 2.11 a 2.12 y 2.18 a 2.19, que reviso en los pasos siguientes.

### Una sola convención: x desde la cola

#### Planteamiento de Wu

La Fig. 2.2 y las Ecs. 2.2 y 2.3 miden $x$ desde la cola ($x = 0$) hasta la superficie ($x = s$). Las Ecs. 2.1 y 2.4 están escritas para una coordenada de profundidad que crece desde la superficie:

$$\frac{dI}{dx} = -\alpha_c I \qquad (2.1), \qquad\qquad -k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 \qquad (2.4)$$

Con $x$ desde la cola, la Ec. 2.1 da un flujo que crece hacia la cola, y la Ec. 2.4 tiene un lado izquierdo negativo y uno derecho positivo.

#### Corrección

Escribo todo con $x$ desde la cola, la convención de la figura. El flujo de calor en la dirección $+x$ es $q = -k~\partial T/\partial x$, y el calor que entra por la superficie es $+k~\partial T/\partial x$:

$$\frac{dI}{dx} = +\alpha_c I \qquad (2.1\ \text{corregida})$$

$$k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 \qquad (2.4\ \text{corregida})$$

La Ec. 2.2 ya es la solución de la 2.1 corregida, y la Ec. 2.3 no cambia. La Ec. 2.5 tampoco, porque un flujo nulo es nulo en cualquier convención.

*Alcance.* Es una corrección de escritura: no cambia los resultados si el código de Wu usó internamente una sola convención, como sugiere que sus temperaturas sean físicas. Importa para quien reproduzca el modelo a partir de las ecuaciones impresas.

> **Resultado de C3:** todas las ecuaciones se escriben con $x$ desde la cola; en la superficie el calor que entra es $+k~\partial T/\partial x$.
>
> **Con este resultado →** las condiciones de frontera de la etapa de cambio de fase (Paso 4, Ec. 2.10) y de la interfaz (Paso 5, Ecs. 2.11 a 2.12) se revisan con esta misma convención.

---

<a id="c4"></a>

## C4: Energía del arco contada dos veces

**Viene de:** Paso 3, fila "Condición en la superficie" (Ecs. 2.3 y 2.4). Lo mismo ocurre en la etapa de cambio de fase (Ecs. 2.7 y 2.10).

### La energía del arco entra una sola vez

#### Planteamiento de Wu

El flujo $(1-R_r) I_0$ entra completo por la superficie (Ec. 2.4) y además se absorbe en volumen dentro de la barra (fuente de la Ec. 2.3). En una barra de largo $L$, la fracción $1 - e^{-\alpha_c L}$ queda contada dos veces: 5.4 % para 1 cm y 15.5 % para 3 cm.

#### Corrección

Hay dos formas consistentes de repartir el flujo, según qué parte penetre en el material:

| Opción | Superficie (Ec. 2.4) | Volumen (Ec. 2.3) | Cuándo usarla |
|---|---|---|---|
| A, todo superficial | $(1-R_r) I_0$ | sin fuente | si el calor del arco llega como conducción y partículas, que no penetran |
| B, reparto | $(1-R_r)(1-f) I_0$ | $(1-R_r) f \alpha_c I_0~e^{-\alpha_c(s-x)}$ | si una fracción $f$ del flujo es radiación que penetra |

Para el arco propongo la opción A: con $\alpha_c$ = 5.6 m⁻¹ la absorción en la capa calentada es del orden de 10⁻⁶ (S1.7), así que quitar la fuente no cambia la temperatura de la superficie, y el balance de energía queda cerrado.

*Alcance.* El efecto sobre la temperatura superficial de un pulso es despreciable; lo que se corrige es el balance de energía de la barra completa.

> **Resultado de C4:** el flujo del arco entra solo por la superficie y la Ec. 2.3 queda sin fuente en volumen.
>
> **Con este resultado →** en la etapa de cambio de fase (Paso 4, Ecs. 2.7 y 2.10) se aplica el mismo criterio.

---

<a id="c5"></a>

## C5: Interfaz y superficie fundida en la etapa de cambio de fase (corrección propuesta para el término convectivo)

**Viene de:** Paso 4 (cambio de fase, Ecs. 2.6 a 2.10), filas "Continuidad de temperatura en la interfaz" (S4.1) y "Condición de frontera en la superficie fundida" (S4.7 a S4.10).

### Continuidad de temperatura

#### Planteamiento de Wu

$$T_c(x = s_m) = T_a(x = s_m) T_m \qquad (2.6)$$

Impresa así, la ecuación iguala una temperatura con un producto de temperaturas.

#### Corrección

Restituyo el signo igual omitido, de acuerdo con la Fig. 2.3:

$$T_c(s_m) = T_a(s_m) = T_m \qquad (2.6~\text{corregida})$$

### Condición en la superficie fundida

#### Planteamiento de Wu

$$-k_a \left.\frac{\partial T_a}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 - \dot m~C_s~T_s \qquad (2.10)$$

El miembro izquierdo tiene el signo de la Ec. 2.4 (C3); la Fig. 2.3 escribe el último término como $\dot m~C_s~\partial T_g/\partial x$, con unidades de W/m³; y $C_s$ no se define.

#### Corrección

Con $x$ desde la cola (C3), la forma dimensionalmente homogénea de la Ec. 2.10 y el calor específico del fundido en la superficie:

$$k_a \left.\frac{\partial T_a}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 - \dot m~C_a(T_s)~T_s \qquad (2.10~\text{corregida})$$

| Elección | Valor | Justificación |
|---|---|---|
| último término | $\dot m~C_s~T_s$, no $\dot m~C_s~\partial T_g/\partial x$ | única forma con unidades de W/m² |
| $C_s$ | $C_a(T_s)$ | la masa que abandona el dominio es fundido a la temperatura superficial |
| referencia de temperatura | 0 K, como en la ecuación impresa | con esta elección mi simulación se aproxima a la $T_s$ máxima y al flujo másico reportados (S4.10) |

*Alcance.* Las dos primeras partes son correcciones de escritura. La elección de $C_s$ y de la referencia es una propuesta: el texto no permite fijarlas y el término retira el 17 % de la energía del arco en mi simulación, de modo que cualquier reproducción del modelo debe declararlas. Una formulación con la masa ablacionada eliminada explícitamente del dominio haría innecesario el término.

> **Resultado de C5:** la interfaz está a $T_m$ y la superficie fundida pierde, además de la radiación, la energía sensible $\dot m~C_a(T_s)~T_s$ de la masa ablacionada.
>
> **Con este resultado →** la condición de Stefan del Paso 5 (frente de fusión, Ecs. 2.11 a 2.13) se escribe con la misma convención.

---

<a id="c6"></a>

## C6: Condición de Stefan sin el flujo del arco en la interfaz

**Viene de:** Paso 5 (frente de fusión, Ecs. 2.11 a 2.13), fila "Condición de Stefan en la interfaz" (S5.1 a S5.3).

### Balance de energía en la interfaz

#### Planteamiento de Wu

$$\begin{aligned} \rho_m H_m v_m = {} & k_{mc} \left.\frac{dT_c}{dx}\right|_{s_m} - k_{ma} \left.\frac{dT_a}{dx}\right|_{s_m} \\ & + (1-R_r)~I(x,t)\big|_{x=s_m} \qquad (2.11) \end{aligned}$$

La ecuación tiene los signos de la coordenada de profundidad, suma el flujo del arco en la interfaz y no da valores para $\rho_m$, $k_{mc}$ ni $k_{ma}$. Con el término de flujo, el material recibe el 195 % de la energía incidente y el espesor fundido se triplica (S5.3 y S5.4).

#### Corrección

En el límite de interfaz delgada solo intervienen los flujos conductivos, que son discontinuos; el flujo del arco atraviesa la interfaz y se absorbe en volumen, donde ya lo contabiliza la Ec. 2.3. Con $x$ desde la cola (C3):

$$\rho_m H_m v_m = k_a(T_m) \left.\frac{\partial T_a}{\partial x}\right|_{s_m^+} - k_c(T_m) \left.\frac{\partial T_c}{\partial x}\right|_{s_m^-} \qquad (2.11~\text{corregida})$$

| Parámetro | Expresión | Valor |
|---|---|---|
| $\rho_m$ | $\left[\rho_c(T_m) + \rho_a(T_m)\right]/2$ | 1743 kg/m³ |
| $k_{mc}$ | $k_c(T_m)$ | 0.417 W/(m·K) |
| $k_{ma}$ | $k_a(T_m)$ | 0.245 W/(m·K) |

La Ec. 2.12 se corrige de la misma manera, dividiendo por $\rho_m H_m$. Un valor positivo de $v_m$ indica fusión (la interfaz avanza hacia la cola) y uno negativo, resolidificación.

*Alcance.* Es una corrección de formulación con efecto numérico grande: el espesor fundido máximo pasa de 1.59 µm a 0.58 µm y el fundido desaparece a 12 µs en lugar de 37 µs (S5.4). Si se quisiera representar una radiación que se absorbe en el frente, debería retirarse esa misma fracción de la superficie y del volumen (C4), de modo que la energía entre una sola vez.

> **Resultado de C6:** la interfaz avanza solo por la diferencia de los flujos conductivos; con las propiedades de la Tabla 2.1, el fundido no supera unos 0.6 µm.
>
> **Con este resultado →** la posición de la interfaz (Ec. 2.13, C7) se integra con esta velocidad, y el espesor fundido que alimenta la etapa de enfriamiento (Paso 7, Ecs. 2.16 a 2.20) se reduce en consecuencia.

---

<a id="c7"></a>

## C7: Posición de la interfaz referida al inicio de la fusión

**Viene de:** Paso 5 (frente de fusión, Ecs. 2.11 a 2.13), fila "Posición de la interfaz" (S5.5).

### Integración de la velocidad de la interfaz

#### Planteamiento de Wu

$$s_m = s - \int v_m~dt \qquad (2.13)$$

Con $s$ igual a la posición actual de la superficie, que retrocede en $\Delta s$, la interfaz queda desplazada en la recesión acumulada y el espesor fundido se sobreestima en esa misma cantidad.

#### Corrección

La velocidad de la Ec. 2.12 es relativa a la barra, de modo que la integral debe partir de la posición de la superficie en el instante $t_0$ en que comienza la fusión:

$$s_m(t) = s(t_0) - \int_{t_0}^{t} v_m~dt' \qquad (2.13~\text{corregida})$$

El espesor fundido es entonces $s(t) - s_m(t) = \int_{t_0}^{t} v_m~dt' - \Delta s(t)$.

*Alcance.* Es una corrección de escritura. Su efecto es del orden de la recesión, entre el 7 y el 11 % del espesor fundido máximo en mis simulaciones; en un método de entalpía en malla fija, como el que empleo, la posición de la interfaz se obtiene directamente del campo de fracción fundida y la corrección se cumple por construcción.

> **Resultado de C7:** la interfaz se integra desde la posición de la superficie al comenzar la fusión; la recesión se resta una sola vez.
>
> **Con este resultado →** la recesión de la superficie (Paso 6, Ecs. 2.14 y 2.15) se examina sin que afecte a la posición de la interfaz.

---

<a id="c8"></a>

## C8: Notación y sumidero de la etapa de enfriamiento

**Viene de:** Paso 7 (enfriamiento natural, Ecs. 2.16 a 2.20), filas "Conducción durante el enfriamiento" (S7.1 y S7.2) y "Condiciones de frontera durante el enfriamiento" (S7.3).

### Ecuaciones de la etapa con la notación de las etapas anteriores

#### Planteamiento de Wu

Las Ecs. 2.16 a 2.19 usan el subíndice $m$ para el fundido y $s$ para el sólido, aunque en las etapas anteriores $\rho_m$ es la densidad promedio de la Ec. 2.11 y $T_s$ la temperatura de la superficie. La Ec. 2.16 incluye una fuente $Q_m(x,t)$ que no se define, y $T_\infty$ no tiene valor.

#### Corrección

Conservo los subíndices $a$ (fundido) y $c$ (sólido) en las tres etapas, identifico $Q_m$ con el sumidero de la Ec. 2.8 y escribo las condiciones con $x$ desde la cola (C3):

$$\rho_a C_a \frac{\partial T_a}{\partial t} = \frac{\partial}{\partial x}\left(k_a \frac{\partial T_a}{\partial x}\right) + Q_p \qquad (2.16~\text{corregida})$$

$$\rho_c C_c \frac{\partial T_c}{\partial t} = \frac{\partial}{\partial x}\left(k_c \frac{\partial T_c}{\partial x}\right) \qquad (2.17~\text{corregida})$$

$$k_a \left.\frac{\partial T_a}{\partial x}\right|_{x=s} = -\sigma\varepsilon\left(T_s^4 - T_\infty^4\right) - \dot m~C_a(T_s)~T_s \qquad (2.18~\text{corregida})$$

$$k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=s} = -\sigma\varepsilon\left(T_s^4 - T_\infty^4\right) \qquad (2.19~\text{corregida})$$

La interfaz sigue la Ec. 2.11 corregida (C6) y la cola, la Ec. 2.5. Para $T_\infty$ adopto $T_0$ = 300 K; su efecto es despreciable (S7.3).

*Alcance.* Es una corrección de escritura sin efecto numérico; elimina la ambigüedad de $C_s$ en la Ec. 2.10 a favor de $C_a$, que es el calor específico que la propia Ec. 2.18 emplea.

> **Resultado de C8:** las tres etapas se escriben con una sola notación y un solo conjunto de condiciones, que difieren solo en la presencia del flujo del arco.
>
> **Con este resultado →** la transformación de coordenadas del Paso 8 (Ecs. 2.21 y 2.23 a 2.26) se examina sobre ecuaciones con notación única.

---

<a id="c9"></a>

## C9: Ecuación transformada del fundido

**Viene de:** Paso 8 (transformación de coordenadas, Ecs. 2.21 y 2.23 a 2.26), fila "Ecuaciones de conducción transformadas" (S8.4 y S8.5).

### Factor difusivo y fuentes

#### Planteamiento de Wu

$$\begin{aligned} \rho_m C_m \frac{\partial T_m}{\partial \tau} = {} & \left(\frac{1}{s-\theta}\right)\frac{\partial}{\partial \eta}\left(k_m \frac{\partial T_m}{\partial \eta}\right) \\ & + \rho_m C_m \frac{(1-\eta)\dot\theta + \eta\dot s}{s-\theta}\frac{\partial T_m}{\partial \eta} + Q(\eta,\tau) \qquad (2.26) \end{aligned}$$

El factor difusivo carece del cuadrado, $Q$ no se define y las Ecs. 2.25 y 2.26 omiten la generación volumétrica de las Ecs. 2.3 y 2.7.

#### Corrección

Con la notación de C8:

$$\begin{aligned} \rho_a C_a \frac{\partial T_a}{\partial \tau} = {} & \frac{1}{(s-\theta)^2}\frac{\partial}{\partial \eta}\left(k_a \frac{\partial T_a}{\partial \eta}\right) \\ & + \rho_a C_a \frac{(1-\eta)\dot\theta + \eta\dot s}{s-\theta}\frac{\partial T_a}{\partial \eta} + Q_p \qquad (2.26~\text{corregida}) \end{aligned}$$

La omisión de la generación volumétrica en las Ecs. 2.25 y 2.26 es coherente con la opción A de C4; la corrección consiste en eliminarla también de las Ecs. 2.3 y 2.7, de modo que las ecuaciones en coordenadas físicas y transformadas coincidan.

*Alcance.* Es una corrección de escritura. Para iniciar la etapa de fusión, la transformación requiere un espesor fundido inicial finito, que el texto no especifica (S8.2); propongo iniciarla cuando la isoterma de $T_m$ haya penetrado una celda del sólido.

> **Resultado de C9:** la ecuación del fundido transformada es dimensionalmente homogénea y es la transformada exacta de la Ec. 2.7 corregida.
>
> **Con este resultado →** la malla del Paso 9 (Ec. 2.22) se aplica sobre ecuaciones consistentes.

---

<a id="c10"></a>

## C10: Orientación y resolución de la malla (corrección propuesta)

**Viene de:** Paso 9 (malla, Ec. 2.22), fila "Discretización de los dominios transformados" (S9.2 y S9.3).

### Celda mínima junto a la interfaz y resolución de la capa de reacción

#### Planteamiento de Wu

La Ec. 2.22 fija la suma de la serie geométrica del sólido y el paso uniforme del fundido, sin indicar el extremo en que se encuentra la celda mínima ni los valores de $n_1$ y $n_2$.

#### Corrección

Ordeno la progresión desde la interfaz hacia la cola, de modo que la celda $j$ del sólido, contada desde $\xi = 1$, mida

$$\Delta\xi_j = \Delta\xi_m~q^{~j-1}, \qquad j = 1, \dots, n_2$$

y fijo el número de celdas por la escala física que debe resolverse:

| Región | Criterio | Valor para una barra de 1 cm y un fundido de 2 µm |
|---|---|---|
| sólido | celda mínima del orden de la del fundido | $n_2 \approx$ 250 con $q$ = 1.05 |
| fundido | celda de algunos nanómetros, menor que $\delta_r \approx$ 3 nm para $T_s$ y de unos 10 nm para el flujo másico | $n_1$ entre 200 y 1000 |

*Alcance.* Es una propuesta: el texto no permite saber qué malla se empleó. Con celdas de 8 nm el flujo másico y el espesor fundido están convergidos y la temperatura superficial máxima queda unos 20 K por debajo de su valor con 2 nm (S9.3).

> **Resultado de C10:** la malla queda definida por su orientación y por la escala de la capa de reacción, y la temperatura superficial deja de depender de un parámetro no reportado.
>
> **Con este resultado →** la validación del Paso 10 (Ecs. 2.27 a 2.29) se examina sabiendo qué magnitudes son sensibles a la malla.

---

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227.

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

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227.

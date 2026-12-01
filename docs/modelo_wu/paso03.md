## Paso 3: Calentamiento sin fusión

**Objetivo:** analizar la formulación de la etapa en que el sólido se calienta, desde el inicio de la descarga hasta que la superficie alcanza la temperatura de fusión.

**Referencia en el modelo original:** sección 2.1.1, Ecs. 2.1 a 2.5 (pp. 23 y 24) y Fig. 2.2. Emplea las propiedades del sólido (Paso 1) y la densidad de flujo $I_0(t)$ (Paso 2).

Dos de las observaciones de este paso (S3.1 y S3.4) tienen un origen común: las figuras miden $x$ desde la cola, mientras que algunas ecuaciones están escritas para una profundidad medida desde la superficie hacia el interior.

![Las dos convenciones del eje que mezclan las Ecs. 2.1 a 2.4](../animaciones/paso3_convencion.svg)

### Absorción volumétrica

#### Formulación original

Wu et al. suponen que una fracción de la densidad de flujo del arco penetra en el sólido y se atenúa según la ley de Beer-Lambert:

$$\frac{dI(x)}{dx} = -\alpha_c I(x) \qquad \text{(Ec. 2.1)}$$

Con la condición $I(s) = (1-R_r) I_0$ en la superficie, escriben la solución

$$I(x) = (1-R_r) I_0~e^{-\alpha_c (s-x)} \qquad \text{(Ec. 2.2)}$$

donde $I(x)$ es la densidad de flujo que alcanza la posición $x$, $\alpha_c$ = 5.6 m⁻¹ el coeficiente de absorción del sólido y $R_r$ el coeficiente de reflexión, no reportado (S1.6).

La representación siguiente compara la densidad de flujo que resulta de la Ec. 2.2 con la que resulta de integrar la Ec. 2.1 tal como está escrita:

![La Ec. 2.2 da un flujo que se debilita; la Ec. 2.1 resuelta como está escrita da un flujo que crece](../animaciones/paso3_error_absorcion.svg)

*Función en el modelo.* Determina la energía absorbida por unidad de volumen, que interviene como término de generación en la ecuación de conducción (Ec. 2.3).

#### Evaluación

**Clasificación: Inconsistencia matemática**

**S3.1 · La Ec. 2.2 no es solución de la Ec. 2.1 (inconsistencia matemática)**

*Demostración.* Si la Ec. 2.2 fuera solución de la Ec. 2.1, su derivada respecto a $x$ debería reproducir la Ec. 2.1.

*Paso 1.* Se escribe la Ec. 2.2 separando el exponente:

$$I(x) = (1-R_r) I_0~e^{u}, \qquad u = -\alpha_c (s-x)$$

*Paso 2.* Como $s$ no depende de $x$, la derivada de $(s-x)$ es $-1$:

$$\frac{du}{dx} = -\alpha_c \cdot (-1) = +\alpha_c$$

*Paso 3.* Por la regla de la cadena:

$$\frac{dI}{dx} = (1-R_r) I_0~e^{u} \cdot \frac{du}{dx} = +\alpha_c~I(x)$$

*Paso 4.* La Ec. 2.1, en cambio, establece:

$$\frac{dI}{dx} = -\alpha_c~I(x)$$

Los signos son opuestos. La discrepancia surge en el paso 2, donde el término $(s-x)$ introduce un signo que la Ec. 2.1 no contempla.

*Evaluación cuantitativa.* Integrando la Ec. 2.1 desde la superficie se obtiene

$$\frac{dI}{I} = -\alpha_c~dx \quad\Rightarrow\quad I(x) = (1-R_r) I_0~e^{+\alpha_c (s-x)}$$

| Posición | Ec. 2.2 | Ec. 2.1 integrada |
|---|---|---|
| superficie, $s - x = 0$ | $1.000~I(s)$ | $1.000~I(s)$ |
| 1 cm hacia el interior | $0.946~I(s)$ | $1.058~I(s)$ |

La Ec. 2.1, tal como está escrita, implica una densidad de flujo que aumenta hacia el interior, es decir, una energía transportada mayor que la que ingresa por la superficie.

*Origen de la inconsistencia.* La Ec. 2.2 utiliza $x$ medido desde la cola, igual que la figura. La Ec. 2.1 corresponde a una profundidad $z = s - x$, creciente hacia el interior, para la cual $dI/dz = -\alpha_c I$ es correcta. El propio texto se refiere a $x$ como "depth".

*Implicaciones sobre el modelo.* Ninguna de carácter numérico si el código empleó la Ec. 2.2, que es la que aparece en la Ec. 2.3. Se trata de una inconsistencia de escritura que dificulta la reproducción del modelo.

[Ver corrección C3](02_correcciones.md#c3)

### Conducción en el sólido

#### Formulación original

$$\rho_c(T) C_c(T) \frac{\partial T_c}{\partial t} = \frac{\partial}{\partial x}\left(k_c(T) \frac{\partial T_c}{\partial x}\right) + (1-R_r)\alpha_c I_0~e^{-\alpha_c (s-x)} \qquad \text{(Ec. 2.3)}$$

| Término | Significado físico | Unidades |
|---|---|---|
| $\rho_c C_c~\partial T/\partial t$ | tasa de almacenamiento de energía en el sólido | W/m³ |
| $\partial/\partial x~(k_c~\partial T/\partial x)$ | divergencia del flujo de calor por conducción | W/m³ |
| $(1-R_r)\alpha_c I_0~e^{-\alpha_c(s-x)}$ | generación volumétrica por absorción (Ecs. 2.1 y 2.2) | W/m³ |

*Función en el modelo.* Determina el campo de temperatura del sólido, $T_c(x,t)$, durante la etapa 1 y en la región que permanece sólida durante la etapa 2.

#### Evaluación

**Clasificación: Consistencia**

**S3.2 · Coherencia del término de generación (consistencia matemática)**

La energía absorbida por unidad de volumen es la que pierde la densidad de flujo al propagarse, $\alpha_c I(x)$; con la Ec. 2.2, esta expresión coincide con el último término de la Ec. 2.3. La ecuación de conducción es, por lo tanto, consistente con la forma correcta de la absorción.

**S3.3 · Relevancia de la generación volumétrica (consistencia física)**

Con $\alpha_c$ = 5.6 m⁻¹, la fracción absorbida en la capa calentada, de algunas décimas de µm, es del orden de 10⁻⁶ (S1.7). En la simulación de la etapa 1, el tiempo necesario para alcanzar 600 K es el mismo con y sin generación volumétrica. La ecuación es no lineal por la dependencia de las propiedades con la temperatura (S1.2) y se resuelve numéricamente.

### Condición de frontera en la superficie

#### Formulación original

$$-k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 \qquad \text{(Ec. 2.4)}$$

El primer término del lado derecho es la densidad de flujo del arco absorbida en la superficie y el segundo, la emitida por radiación. Las dos representaciones siguientes muestran, respectivamente, los dos miembros de la Ec. 2.4 evaluados cuando la superficie alcanza 600 K y el balance de energía de la barra:

![Los dos lados de la Ec. 2.4 tienen signo opuesto](../animaciones/paso3_error_signo.svg)

![La barra recibe más energía de la que llega del arco](../animaciones/paso3_error_energia.svg)

*Función en el modelo.* Es la condición por la que ingresa la energía del arco durante la etapa 1.

#### Evaluación

**Clasificación: Inconsistencia matemática y física**

**S3.4 · Signo de la condición de frontera (inconsistencia matemática)**

*Demostración.*

*Paso 1.* Con $x$ medido desde la cola, la superficie es la región más caliente durante el calentamiento; por lo tanto, $\partial T/\partial x > 0$ en $x = s$.

*Paso 2.* El miembro izquierdo de la Ec. 2.4, $-k_c~\partial T/\partial x$, es entonces negativo, puesto que $k_c > 0$.

*Paso 3.* El miembro derecho, $(1-R_r) I_0 - \sigma\varepsilon T_s^4$, es positivo: la densidad de flujo del arco es del orden de 10⁹ W/m², y la emisión radiativa, del orden de 10³ W/m².

*Paso 4.* Una igualdad entre un término negativo y uno positivo no puede satisfacerse.

*Evaluación cuantitativa.* En la simulación del Paso 3, cuando la superficie alcanza 600 K (t = 0.25 µs), $k_c$ = 0.42 W/(m·K) y $\partial T/\partial x$ = +1.7×10⁹ K/m:

| Miembro | Cálculo | Valor |
|---|---|---|
| izquierdo, según la Ec. 2.4 | $-(0.42)(+1.7\times10^{9})$ | −7.1×10⁸ W/m² |
| derecho | $(1-R_r) I_0 - \sigma\varepsilon T_s^4$, con $R_r = 0$ | +7.1×10⁸ W/m² |

La igualdad de las magnitudes no constituye una prueba independiente: la simulación impone la condición con el signo corregido, de modo que ambos valores coinciden por construcción. El ejemplo ilustra que, con la convención de la figura, la Ec. 2.4 asigna a un mismo flujo signos opuestos en sus dos miembros.

*Origen de la inconsistencia.* Según la ley de Fourier, $q = -k~\partial T/\partial x$ es el flujo de calor en la dirección $+x$, hacia la superficie. El calor que ingresa se dirige hacia la cola, en la dirección $-x$, y su magnitud es $+k~\partial T/\partial x$. Si se emplea la profundidad $z$, creciente hacia el interior, el calor que ingresa es $-k~\partial T/\partial z$, y la Ec. 2.4 resulta correcta. Gatsonis et al. (2007, p. 6), de quienes proviene esta condición, adoptan una convención explícita según la cual el flujo aplicado es "negative when directed into the Teflon domain". Wu et al. reproducen la forma de la ecuación sin esa convención y con el eje de su Fig. 2.2.

**S3.5 · Doble contabilización de la energía del arco (inconsistencia física)**

*Demostración.* Se integra la Ec. 2.3 sobre la barra, de $x = 0$ a $x = s$. El resultado es un balance de energía por unidad de área:

$$\frac{dE}{dt} = Q_{ext} + Q_{vol}$$

| Término | Expresión | Significado | Unidades |
|---|---|---|---|
| $E$ | $\int_0^s \rho_c C_c T~dx$ | energía interna de la barra por unidad de área | J/m² |
| $Q_{ext}$ | $\big[k_c~\partial T/\partial x\big]_0^s$ | potencia que ingresa por los extremos | W/m² |
| $Q_{vol}$ | $\int_0^s (1-R_r)\alpha_c I_0~e^{-\alpha_c (s-x)}~dx$ | potencia aportada por la generación volumétrica | W/m² |

*Paso 1.* En la cola no ingresa energía (Ec. 2.5); en la superficie ingresa la potencia fijada por la Ec. 2.4 corregida (C3):

$$Q_{ext} = (1-R_r) I_0 - \sigma\varepsilon T_s^4$$

*Paso 2.* La integral de la generación volumétrica es inmediata:

$$Q_{vol} = (1-R_r) I_0~\left(1 - e^{-\alpha_c s}\right)$$

*Paso 3.* Despreciando la radiación (S3.6), la suma es:

$$\frac{dE}{dt} = (1-R_r) I_0~\left[1 + \left(1 - e^{-\alpha_c s}\right)\right]$$

*Paso 4.* La potencia que llega del arco por unidad de área es $(1-R_r) I_0$. El término $\left(1 - e^{-\alpha_c s}\right)$ corresponde, por lo tanto, a energía contabilizada dos veces: la fracción del flujo que ya ingresó por la superficie se suma nuevamente como generación volumétrica.

*Evaluación cuantitativa.* La longitud de la barra no se reporta (S0.2):

| Longitud de la barra | Energía recibida por la barra | Exceso |
|---|---|---|
| 1 cm | 105.4 % de la incidente | 5.4 % |
| 3 cm | 115.5 % de la incidente | 15.5 % |

*Implicaciones sobre el modelo.* El exceso se distribuye en centímetros de barra, mientras que el calentamiento de un pulso se concentra en algunas décimas de µm; por esa razón, el tiempo necesario para alcanzar 600 K es el mismo con y sin generación volumétrica. La temperatura superficial apenas se modifica, pero el balance de energía de la barra no se conserva.

*Origen de la inconsistencia.* La absorción volumétrica proviene del modelo de Arai, en el que una fracción del flujo es radiación penetrante que no se contabiliza además en la superficie. Gatsonis et al. (2007) no incluyen absorción volumétrica. La formulación de Wu et al. combina la condición de superficie de Gatsonis et al. con la generación volumétrica de Arai.

**S3.6 · Emisión radiativa (consistencia física)**

A 600 K la superficie emite $\sigma\varepsilon T^4$ = 6.8×10³ W/m², unas 10⁵ veces menos que la densidad de flujo del arco, del orden de 10⁹ W/m².

[Ver corrección C3](02_correcciones.md#c3)

[Ver corrección C4](02_correcciones.md#c4)

### Condición de frontera en la cola

#### Formulación original

$$-k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=0} = 0 \qquad \text{(Ec. 2.5)}$$

*Función en el modelo.* Cierra el problema en el extremo posterior de la barra.

#### Evaluación

**Clasificación: Consistencia**

**S3.7 · Influencia de la condición en la cola (consistencia)**

Un flujo nulo lo es en cualquier convención de signos, de modo que la Ec. 2.5 no se ve afectada por S3.4. Durante un pulso el calor penetra algunas décimas de µm, mucho menos que la longitud de la barra, y la condición en la cola no influye en la solución. Gatsonis et al. (2007) emplean en su lugar un disipador de calor, cuya relevancia aparece al simular secuencias de pulsos.

### Condición inicial y duración de la etapa

#### Formulación original

Para la etapa 2, Wu et al. indican que "the initial value of the temperature at any point in the propellant is obtained from the final temperature distribution in the first stage", pero no especifican la temperatura inicial de la etapa 1. En los resultados afirman que la superficie alcanza 600 K "after a relaxation time of approximately 0.5 µs" (p. 31).

*Función en el modelo.* Determina el instante en que comienza la fusión y, con ella, la ablación.

#### Evaluación

**Clasificación: Información insuficiente**

**S3.8 · Temperatura inicial no especificada (información insuficiente)**

Solo el caso de validación indica $T_0$ = 300 K. La simulación de esta reconstrucción adopta el mismo valor.

**S3.9 · Tiempo hasta la fusión (pendiente de verificación)**

Simulé la etapa 1 con las propiedades del sólido de la Tabla 2.1, $T_0$ = 300 K y las densidades de flujo reconstruidas en el Paso 2:

| Densidad de flujo | $R_r$ | Tiempo hasta 600 K |
|---|---|---|
| $0.05~\lvert V_C I\rvert/A_g$ (lectura compatible con la Fig. 2.8) | 0 | 0.25 µs |
| $0.05~\lvert V_C I\rvert/A_g$ | 0.6 | 0.53 µs |
| $0.05~I^2 R_{eq}/A_g$ (C2) | 0 | 0.75 µs |

Con la lectura de la densidad de flujo compatible con la Fig. 2.8, el tiempo de 0.5 µs reportado requiere $R_r \approx 0.6$. Sin el valor de $R_r$, el resultado de los autores no puede verificarse. Al inicio de la fusión, el calor ha penetrado unas 0.3 µm.

[Ver simulación del Paso 3](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso3_calentamiento.ipynb)

> **Síntesis del paso 3:** la ecuación de conducción en el sólido (Ec. 2.3) y la condición adiabática en la cola (Ec. 2.5) son consistentes. Las Ecs. 2.1 y 2.4 están escritas en una convención del eje distinta de la empleada en la figura y en la Ec. 2.2 (S3.1 y S3.4), y la energía absorbida en el volumen se contabiliza dos veces (S3.5). Ambas inconsistencias tienen un efecto numérico pequeño sobre la temperatura superficial, pero impiden reproducir el modelo directamente a partir de las ecuaciones publicadas y, en el segundo caso, violan la conservación de la energía.
>
> **Implicación para el paso siguiente:** con el sólido a la temperatura de fusión, el paso siguiente examina la etapa de cambio de fase: la conducción en el fundido y la despolimerización (Ecs. 2.6 a 2.10).

---


# Modelo de ablación por arco del PTFE: Wu et al. (2025), capítulo 2

Reconstrucción paso a paso del modelo de ablación por arco del PTFE de Wu et al. (2025),
*Numerical Simulation of Pulsed Plasma Thruster*, capítulo 2 (pp. 21 a 37). En cada paso se
registran las ecuaciones tal como las plantean los autores, sus supuestos, el tratamiento de
las fronteras y el estado de la verificación.

Ecuaciones originales: Wu, J. et al. (2025), Springer, https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).

---

## Paso 0: Escenario y supuestos globales

**Pregunta:** ¿qué decide Wu et al. sobre el sistema antes de escribir la primera ecuación?

**Viene de:** capítulo 2, introducción y sección 2.1 (pp. 21 a 23).

### Dominio y geometría

#### Ecuaciones de partida

El propelente es una barra de PTFE cuya cara expuesta recibe el arco. El modelo es unidimensional a lo largo del eje de la barra:

| Símbolo | Significado |
|---|---|
| $x$ | posición a lo largo de la barra |
| $x = 0$ | cola de la barra (extremo opuesto al arco) |
| $x = s(t)$ | superficie ablacionada (cara expuesta al arco) |
| $x = s_m(t)$ | interfaz entre sólido y fundido; aparece en la etapa de cambio de fase (Paso 4, Ecs. 2.6 a 2.10) |
| $A_g = h w$ | área de la cara expuesta: separación $h$ por ancho $w$ de los electrodos |

![Dominio unidimensional: barra de PTFE entre x = 0 y x = s, calentada por el arco en la cara](../animaciones/paso0_dominio.svg)

El arco entrega el mismo flujo en toda la cara, así que la temperatura cambia solo a lo largo de $x$: cualquier corte vertical de la barra tiene la misma temperatura en toda su altura. Por eso basta una coordenada.

Para qué sirve: define dónde se aplican las ecuaciones de conducción del sólido (Ec. 2.3), del fundido (Ec. 2.7) y del enfriamiento (Ecs. 2.16 a 2.17), y sus condiciones de frontera.

#### Estado y análisis

**Estado: Ambiguo**

**S0.1 · Modelo 1D**

Reducir el problema a 1D supone que el flujo de calor es **uniforme sobre toda la cara** $A_g$. Wu no lo declara de forma explícita. En un PPT real la corriente se concentra cerca de los electrodos y la erosión de la cara no es pareja, así que el modelo describe una **cara promedio**.

**S0.2 · Longitud de la barra**

Wu llama $s$ a la longitud del propelente, pero no reporta su valor. Para el problema térmico no importa mientras la barra sea mucho más larga que la capa calentada (del orden de 1 µm en un pulso), pero sí define la malla del sólido (Paso 9, malla, Ec. 2.22).

**S0.3 · Convención del eje**

En las Figs. 2.2 a 2.4, $x$ crece desde la cola hacia el arco. Reviso en el Paso 3 (calentamiento sin fusión) si las condiciones de frontera, Ecs. 2.4 y 2.5, usan la misma convención.

### El material

#### Ecuaciones de partida

Wu describe el PTFE con estos datos:

| Propiedad | Valor según Wu |
|---|---|
| Fórmula de la unidad repetitiva | C₂F₄ |
| Energía del enlace C–F | 466 kJ/mol |
| Conductividad térmica | 0.24 W/(m·K) |
| Temperatura de fusión $T_m$ | 600 K |
| Viscosidad del fundido | 10¹¹ a 10¹² Pa·s |
| Disociación de enlaces C–C | 720 K |

Supuestos del modelo sobre el material:

- medio continuo y homogéneo, con propiedades que dependen solo de la temperatura (Tabla 2.1, que reviso en el Paso 1, propiedades del PTFE);
- fusión **nítida** en $T_m$ = 600 K;
- por debajo de $T_m$ el PTFE es sólido cristalino y por encima es un fundido que conserva su forma por su alta viscosidad.

Para qué sirve: fija qué ecuación de conducción se usa en cada zona (sólido o fundido) y dónde empieza la despolimerización.

#### Estado y análisis

**Estado: Correcto**

Los supuestos son coherentes entre sí y están declarados. Registro sus límites:

**S0.4 · Medio homogéneo**

El PTFE real es semicristalino, con zonas cristalinas y amorfas. El modelo usa propiedades promedio y no distingue esas fases. Para la ablación por arco, donde el calor entra por la superficie, es una simplificación aceptable.

**S0.5 · Fusión nítida**

En un polímero semicristalino la fusión ocurre en un intervalo de temperatura, no en un punto. El modelo la trata como nítida en 600 K. Su efecto sobre la ablación es pequeño, porque la superficie supera ampliamente esa temperatura.

**S0.6 · Datos descriptivos**

La energía del enlace C–F, la viscosidad del fundido y la temperatura de disociación describen el material, pero no entran en ninguna ecuación del modelo.

### Las tres etapas

#### Ecuaciones de partida

Según la fase del material, Wu divide la ablación en tres etapas:

| Etapa | Condición | Qué ocurre | Ecuaciones de Wu |
|---|---|---|---|
| 1. Calentamiento | descarga activa, $T_s < T_m$ | el sólido se calienta sin fundirse | Paso 3: Ecs. 2.1 a 2.5 |
| 2. Cambio de fase | descarga activa, $T_s \ge T_m$ | coexisten sólido y fundido; el fundido se despolimeriza | Pasos 4, 5 y 6: Ecs. 2.6 a 2.15 |
| 3. Enfriamiento natural | descarga terminada, $I_0 = 0$ | el fundido caliente sigue ablando (retardo de ablación) | Paso 7: Ecs. 2.16 a 2.20 |

$T_s$ es la temperatura de la superficie ablacionada.

Para qué sirve: organiza el modelo. Cada etapa tiene sus propias ecuaciones y condiciones de frontera, y la distribución final de temperatura de una etapa es la condición inicial de la siguiente.

#### Estado y análisis

**Estado: Correcto**

**S0.7 · Criterio de cambio de etapa**

El paso de la etapa 1 a la 2 lo decide la temperatura de la superficie, y el de la 2 a la 3, el fin de la descarga. Es un criterio claro y fácil de implementar.

La etapa 3 es la que permite estudiar el **retardo de ablación**, uno de los objetivos del capítulo: el fundido sigue caliente después de que la corriente se apaga.

### Cómo sale la masa

#### Ecuaciones de partida

Wu describe así la pérdida de masa:

- los enlaces C–C se disocian y liberan pequeñas moléculas fluorocarbonadas, sobre todo monómero C₂F₄;
- el C₂F₄ tiene una presión de vapor muy alta y, una vez separado de la cadena, **se desprende de inmediato** de la superficie y forma una capa de gas denso frente a ella;
- el proceso no tiene una temperatura umbral definida.

En el modelo la masa sale solo por despolimerización del fundido: Wu integra la tasa de Arrhenius en la capa fundida (Ec. 2.15). La emisión de partículas se discute de forma cualitativa en los resultados, pero no se modela.

Para qué sirve: justifica que el flujo másico se calcule como la tasa de despolimerización integrada en el fundido (Ec. 2.15, Paso 6, flujo másico y recesión).

#### Estado y análisis

**Estado: Ambiguo**

**S0.8 · Liberación inmediata del monómero**

Suponer que el C₂F₄ sale apenas se forma equivale a suponer que su transporte hasta la superficie es instantáneo. Wu no lo plantea como supuesto, aunque decide cuánta masa sale y cuándo. Lo evalúo en el Paso 6 (flujo másico y recesión, Ecs. 2.14 a 2.15).

**S0.9 · 720 K frente a 600 K**

El texto dice que los enlaces C–C se disocian a 720 K, pero el modelo integra la despolimerización desde $T_m$ = 600 K. En la práctica no hay conflicto: con los parámetros cinéticos de Wu (Tabla 2.1: $A_p$ = 3.1×10¹⁹ s⁻¹, $B_p$ = 41 769 K, que entran en la Ec. 2.8), el tiempo de reacción $1/(A_p e^{-B_p/T})$ es de unos $6\times10^{10}$ s a 600 K y de unos $5\times10^{5}$ s a 720 K. Baja a 1 ms en 1100 K y a 3 µs en 1300 K. En la escala del pulso (µs) la ablación solo es apreciable por encima de unos 1300 K.

**S0.10 · Partículas**

El capítulo se propone analizar la emisión de partículas, pero el modelo no tiene ningún mecanismo que la produzca. Las conclusiones sobre partículas se infieren del espesor del fundido que muestran las Figs. 2.10 y 2.14 (Paso 11, resultados).

### Fuente de calor y ley de conducción

#### Ecuaciones de partida

- El arco entrega un flujo de calor $I_0(t)$ a la superficie. Una fracción se refleja (coeficiente $R_r$) y otra puede absorberse en volumen (coeficiente $\alpha$). Wu lo define en la p. 30 como $I_0 = 0.05 V(t)I(t)/A_g$; lo reviso en el Paso 2 (fuente de calor).
- La superficie pierde energía por radiación, $\sigma\varepsilon T_s^4$ (término de las Ecs. 2.4 y 2.10).
- La cola de la barra es adiabática (Ec. 2.5).
- El acoplamiento es **en un solo sentido**: el circuito fija $I_0(t)$ y la masa ablacionada no modifica el circuito ni el plasma.
- La conducción sigue la ley de Fourier, $q = -k \partial T/\partial x$.

Para qué sirve: define las entradas de energía de todas las etapas.

#### Estado y análisis

**Estado: Ambiguo**

**S0.11 · Acoplamiento en un solo sentido**

En un PPT real la masa ablacionada cambia la resistencia y la inductancia del plasma, y con ellas la corriente. Wu desacopla esos efectos. Es razonable para estudiar el material, pero el $I_0(t)$ resultante no es el de un propulsor real. Lo reviso en el Paso 2 (fuente de calor).

**S0.12 · Ley de Fourier**

En este capítulo Wu usa la ley de Fourier sin discutirla. En el capítulo 3, para pulsos láser, los mismos autores usan conducción no-Fourier. Queda registrado como supuesto del modelo de arco.


> **Resultado del paso 0:** modelo 1D de una cara promedio, PTFE homogéneo con fusión nítida en 600 K, tres etapas, masa que sale solo como monómero liberado de inmediato, fuente de calor impuesta desde el circuito y conducción de Fourier. Estado global: Ambiguo, por tres supuestos implícitos que reviso más adelante (S0.1, S0.8 y S0.11).
>
> **Con este resultado →** sé qué zonas tiene el dominio y qué fenómenos entran. El siguiente paso es revisar las propiedades del PTFE que alimentan todas las ecuaciones (Tabla 2.1).

---

## Paso 1: Propiedades del PTFE

**Pregunta:** ¿con qué propiedades del material alimenta Wu las ecuaciones del modelo, y son coherentes entre sí?

**Viene de:** Tabla 2.1 (p. 32). Las propiedades entran en las ecuaciones de conducción (Ecs. 2.3, 2.7, 2.16 y 2.17), en las condiciones de frontera (Ecs. 2.4 y 2.10), en la interfaz (Ecs. 2.11 y 2.12) y en la ablación (Ecs. 2.8, 2.14 y 2.15).

### Propiedades térmicas del sólido y del fundido

#### Ecuaciones de partida

Wu da cada propiedad como función de la temperatura $T$ en K. El subíndice $c$ es el sólido cristalino ($T < T_m$) y el subíndice $a$, el fundido ($T \ge T_m$):

| Propiedad | Fase | Expresión de Wu |
|---|---|---|
| Conductividad, W/(m·K) | sólido | $\lambda_c = (5.023 + 6.11\times10^{-2}T)\times10^{-2}$ |
| | fundido | $\lambda_a = (87.53 - 0.14T + 5.82\times10^{-5}T^2)\times10^{-2}$ |
| Densidad, kg/m³ | sólido | $\rho_c = (2.119 + 7.92\times10^{-4}T - 2.105\times10^{-6}T^2)\times10^{3}$ |
| | fundido | $\rho_a = (2.07 - 7\times10^{-4}T)\times10^{3}$ |
| Calor específico, J/(kg·K) | sólido | $C_c = 514.9 + 1.563T$ |
| | fundido | $C_a = 904.2 + 0.653T$ |

Estas expresiones **no son ecuaciones numeradas** del texto: son filas de la Tabla 2.1 ("Calculation parameters", p. 32). Wu las usa como coeficientes dentro de las ecuaciones numeradas:

| Propiedad | Ecuaciones de Wu donde entra |
|---|---|
| $\rho_c$, $C_c$, $\lambda_c$ (sólido) | Ec. 2.3 (conducción en el sólido), Ecs. 2.4 y 2.5 (fronteras) y Ec. 2.11 (interfaz) |
| $\rho_a$, $C_a$, $\lambda_a$ (fundido) | Ec. 2.7 (conducción en el fundido), Ec. 2.10 (frontera), Ec. 2.11 (interfaz) y Ec. 2.15 (flujo másico, solo $\rho_a$) |
| las seis, con otros subíndices | Ecs. 2.16 a 2.20 (enfriamiento) y Ecs. 2.25 a 2.26 (coordenadas transformadas) |

**Forma de cada expresión.** Escritas alrededor del inicio de su rango de uso, cada una se lee como un valor de partida más una variación por kelvin:

| Propiedad | Forma | Valor al inicio | Pendiente al inicio | Cambio en su rango |
|---|---|---|---|---|
| $\lambda_c$ | recta | 0.232 W/(m·K) a 298 K | +6.1×10⁻⁴ W/(m·K²) | +79 % hasta 600 K |
| $\rho_c$ | parábola | 2168 kg/m³ a 298 K | −0.46 kg/(m³·K) | −15 % hasta 600 K |
| $C_c$ | recta | 981 J/(kg·K) a 298 K | +1.56 J/(kg·K²) | +48 % hasta 600 K |
| $\lambda_a$ | parábola | 0.245 W/(m·K) a 600 K | −7.0×10⁻⁴ W/(m·K²) | −73 % hasta 1439 K |
| $\rho_a$ | recta | 1650 kg/m³ a 600 K | −0.70 kg/(m³·K) | −36 % hasta 1439 K |
| $C_a$ | recta | 1296 J/(kg·K) a 600 K | +0.65 J/(kg·K²) | +42 % hasta 1439 K |

El rango del sólido va de 298 K a la fusión y el del fundido, de la fusión a la temperatura superficial máxima de la Fig. 2.9.

Wu cita la tabla con las referencias [10, 11] del capítulo (p. 31), sin explicar cómo se obtuvieron las expresiones. La [10] está impresa como "Aral N." y la [11] como "Arai N."; "Aral" es una errata de "Arai": el mismo artículo (AIAA J. 17(6), 1979) aparece como "Arai N." en la referencia 1 del capítulo 3 del libro y como "Arai, Norio" en Gatsonis et al. (2007). En el modelo del grupo de WPI del que Wu parte (Gatsonis et al., 2007), las mismas propiedades son **rectas** en cada fase, construidas con dos valores medidos por Clark (1971) a dos temperaturas de referencia. Wu usa en cambio **parábolas** para $\lambda_a$ y $\rho_c$; esa forma no viene de Gatsonis et al., y no he podido verificar su origen en los trabajos de Arai. En cualquier caso son ajustes a mediciones, confiables solo en el rango de temperatura medido, y ni Wu ni la tabla indican ese rango.

En el texto la conductividad se llama $k$ y en la tabla $\lambda$; son la misma propiedad.

Con estas tres propiedades se obtiene la difusividad térmica, que controla qué tan rápido penetra el calor:

$$a = \frac{\lambda}{\rho C}$$

![Anatomía de la barra: dónde actúa cada propiedad de la Tabla 2.1](../animaciones/paso1_anatomia.svg)

Para qué sirve: son los coeficientes de todas las ecuaciones de conducción, de frontera y de interfaz del modelo (tabla de arriba).

#### Estado y análisis

**Estado: Ambiguo**

**S1.1 · Rango de validez no declarado**

*La idea.* Las expresiones de la Tabla 2.1 son ajustes a mediciones, y un ajuste solo describe bien el material dentro del rango de temperatura en que se midió. Fuera de ese rango el polinomio sigue dando números, pero ya no hay datos que los respalden. Wu no dice hasta qué temperatura valen, y en la simulación la superficie llega a 1439 K (Fig. 2.9).

*Por qué miro la conductividad del fundido.* Es una parábola, y toda parábola con coeficiente positivo en $T^2$ baja, llega a un mínimo y vuelve a subir. Esta tiene el mínimo en 1203 K, dentro de la zona que simula Wu. No sé si ese mínimo es del PTFE o solo de la forma del polinomio.

*Qué es la difusividad.* La difusividad $a = \lambda/(\rho C)$ dice qué tan rápido se propaga el calor hacia adentro: en un tiempo $t$ el calor alcanza una distancia del orden de $\sqrt{a t}$.

| T [K] | $\lambda_a$ [W/(m·K)] | $a$ del fundido [m²/s] | Distancia en 1 µs |
|---|---|---|---|
| 600 | 0.245 | 1.14×10⁻⁷ | 0.34 µm |
| 900 | 0.087 | 4.0×10⁻⁸ | 0.20 µm |
| 1203 | 0.033 | 1.6×10⁻⁸ | 0.13 µm |
| 1439 | 0.066 | 3.4×10⁻⁸ | 0.18 µm |

*Por qué cambia el resultado.* Con difusividad baja el calor no alcanza a entrar y se queda en la superficie, que se calienta más. Como la despolimerización depende de forma exponencial de la temperatura (Arrhenius, Ec. 2.8), unos pocos kelvin de diferencia cambian mucho la masa ablacionada. Si el mínimo de 1203 K es un efecto del polinomio, el modelo puede estar calculando una superficie más caliente y más ablación de la real.

*Lo que dice la literatura.* Gatsonis et al. (2007, sec. V.S) advierten que las propiedades del PTFE a alta temperatura están poco caracterizadas y dependen del método de fabricación, y muestran que el flujo másico calculado cambia varias veces según el conjunto de propiedades que se use (su Fig. 16).

**S1.2 · Por la forma de las expresiones, la conducción es no lineal**

*La idea.* Si $\lambda$, $\rho$ y $C$ fueran constantes, la ecuación de conducción sería lineal: al duplicar el flujo de calor se duplica el aumento de temperatura, se pueden sumar soluciones y existen fórmulas exactas, como la Ec. 2.27. En Wu las propiedades dependen de $T$, y la Ec. 2.3 queda con coeficientes que dependen de la propia incógnita:

$$\rho(T) C(T) \frac{\partial T}{\partial t} = \frac{\partial}{\partial x}\left(\lambda(T) \frac{\partial T}{\partial x}\right)$$

La temperatura que se quiere calcular cambia los coeficientes mientras se calcula. Eso es una ecuación no lineal: no hay fórmula general, duplicar el flujo no duplica la temperatura y hay que resolverla numéricamente, paso a paso en el tiempo.

*Consecuencia para la validación.* Wu valida su código con la Ec. 2.27, que solo vale con propiedades constantes. Esa prueba muestra que el código resuelve bien la ecuación lineal, pero no prueba la parte no lineal que usa en la simulación real. Lo reviso en el Paso 10 (validación).

*Dónde deja de tener sentido cada forma.*

| Expresión | Qué pasa | ¿Afecta al modelo? |
|---|---|---|
| $\rho_c$ (parábola) | máximo en 188 K: por debajo, la densidad bajaría al enfriar | no, el modelo empieza en 298 K |
| $\rho_a$ (recta) | densidad cero en 2957 K, lo cual es imposible | no, el modelo llega a 1439 K |
| $\lambda_a$ (parábola) | mínimo en 1203 K y después la conductividad sube | **sí**, cae dentro de 600 a 1439 K |

Por eso S1.1 se concentra en la conductividad del fundido: es la única cuyo comportamiento raro ocurre donde el modelo trabaja.

**S1.3 · Saltos en la fusión**

*La idea.* Al fundirse, en $T_m$ = 600 K, el material pasa de las ecuaciones del sólido a las del fundido y sus propiedades cambian de golpe:

| Propiedad | Sólido | Fundido | Qué significa |
|---|---|---|---|
| $\lambda$ [W/(m·K)] | 0.417 | 0.245 | el fundido conduce 1.7 veces peor: cuando la superficie se funde, el calor se acumula más ahí |
| $\rho$ [kg/m³] | 1836 | 1650 | el fundido es 11 % menos denso: el material se expande al fundirse |
| $C$ [J/(kg·K)] | 1453 | 1296 | el fundido necesita menos energía por kelvin para calentarse |

Los saltos no son un error: el cambio de fase los produce, y el modelo los maneja con la condición de interfaz (Ec. 2.11).

*Por qué marco el calor específico.* En muchos materiales el calor específico del líquido es igual o mayor que el del sólido. Aquí baja, y puede ser un rasgo del ajuste más que del PTFE. No contradice ninguna ecuación; lo registro para confirmarlo en los trabajos de Arai.

**S1.4 · La densidad del fundido cambia mucho**

*La idea.* El fundido pasa de 1650 kg/m³ en 600 K a 1063 kg/m³ en 1439 K: pierde un 36 % de densidad. Si la masa se conserva y la densidad baja, el volumen tiene que crecer: una capa de fundido de 1 µm se haría unas 1.55 veces más gruesa (1650/1063).

*El problema.* El modelo 1D mantiene fijas las posiciones $x$: el material no se mueve ni se estira. Usa $\rho(T)$ en la ecuación de energía, pero no deja que el material se expanda, así que cambia la densidad sin cambiar el volumen y la masa no se conserva exactamente.

*Cómo lo manejan los modelos de esta familia.* Gatsonis et al. (2007) reconocen que desprecian la dilatación térmica, y por eso calculan la recesión con la densidad del sólido antes de calentarse y no con la de la superficie. Es la misma idea de la corrección C1: S1.4 y S1.5 son dos caras del mismo supuesto, que el modelo ignora la dilatación.

[Ver simulación del Paso 1](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso1_propiedades.ipynb)

### Densidad de referencia

#### Ecuaciones de partida

| Símbolo | Valor | Definición según Wu |
|---|---|---|
| $\rho_{ref}$ | 1933 kg/m³ | densidad de referencia del PTFE a $T_c$ = 298 K |

Entra en la velocidad de recesión de la superficie (Ec. 2.14):

$$v = -\frac{\dot m}{\rho_{ref}}$$

Para qué sirve: convierte el flujo másico ablacionado en cuánto retrocede la superficie (Paso 6, flujo másico y recesión).

#### Estado y análisis

**Estado: Ambiguo**

**S1.5 · La densidad de referencia no coincide con la densidad del sólido de la misma tabla**

*La idea.* Wu define $\rho_{ref}$ como la densidad del PTFE a $T_c$ = 298 K (p. 26); el subíndice $c$ es el del sólido. La misma Tabla 2.1 da la densidad del sólido como función de $T$, $\rho_c = (2.119 + 7.92\times10^{-4}T - 2.105\times10^{-6}T^2)\times10^{3}$. Evaluada en 298 K:

| Término | Cálculo | Valor |
|---|---|---|
| constante | 2.119 | 2.119 |
| lineal | 7.92×10⁻⁴ × 298 | +0.236 |
| cuadrático | 2.105×10⁻⁶ × 298² | −0.187 |
| suma × 10³ | | **2168 kg/m³** |

Para el mismo estado la tabla da 2168 kg/m³ en una fila y 1933 kg/m³ en otra. Busqué si 1933 corresponde a otro estado de la tabla y no coincide con ninguno:

| Posibilidad | Resultado |
|---|---|
| sólido a 298 K | 2168 kg/m³ |
| fundido a 298 K (extrapolando su recta) | 1861 kg/m³ |
| temperatura a la que el sólido tiene 1933 kg/m³ | unos 540 K |
| temperatura a la que el fundido tendría 1933 kg/m³ | unos 196 K, donde no hay fundido |

*Dónde entra cada densidad.* En el capítulo aparecen cinco valores, y cada uno entra en ecuaciones distintas:

| Densidad | Valor | Ecuación | Para qué |
|---|---|---|---|
| $\rho_c(T)$ | 2168 a 298 K, 1836 a 600 K | Ec. 2.3 | calentar el sólido |
| $\rho_a(T)$ | 1650 a 600 K | Ecs. 2.7 y 2.15 | calentar el fundido y calcular la masa ablacionada |
| $\rho_m$ | promedio de sólido y fundido en $T_m$, unos 1743 | Ecs. 2.11 y 2.12 | avance del frente de fusión |
| $\rho_{ref}$ | 1933 | Ec. 2.14 | convertir la masa ablacionada en recesión |
| $\rho_c$ constante | 1914 | validación, Ec. 2.27 (p. 29) | caso de prueba con propiedades constantes |

Dos detalles de notación: $\rho_m$ es el promedio de sólido y fundido en la Ec. 2.11, pero en las Ecs. 2.16 y 2.26 el mismo símbolo es la densidad del fundido; y Wu nunca da el valor numérico de $\rho_m$.

*Qué dice la resolución.* En la sección de resultados (2.3, Figs. 2.8 a 2.14) Wu no vuelve a mencionar la densidad. Que la recesión de la Fig. 2.10 se calculó con 1933 kg/m³ es una inferencia a partir de la Ec. 2.14 y la Tabla 2.1, no algo que los autores confirmen.

*Qué afecta en los cálculos.* $\rho_{ref}$ solo entra en la recesión, $v = -\dot m/\rho_{ref}$:

| Resultado | ¿Cambia con $\rho_{ref}$? |
|---|---|
| temperatura $T(x,t)$ | prácticamente no |
| flujo másico $\dot m$ y masa ablacionada por pulso | no: la Ec. 2.15 usa $\rho_a$ |
| velocidad de recesión y retroceso de la superficie | sí: con 1933 sale 12 % mayor que con 2168 |
| posición de la superficie en la simulación | casi nada: el retroceso es del orden de 0.1 µm frente a una capa fundida de 1 a 2 µm |

La masa ablacionada, que es la que importa para el empuje, no cambia. Lo que cambia es cuánta barra se consume por pulso, que sirve para estimar cuántos disparos aguanta el propelente.

*Por qué queda como Ambiguo y no como Error.* El mismo valor de 1933 kg/m³ aparece como densidad de referencia en las tablas de parámetros de los capítulos 3 y 5, así que es un valor elegido a propósito y no una errata. Lo que Wu no explica es de dónde sale ni por qué no coincide con su propia función del sólido a 298 K.

[Ver corrección propuesta C1](02_correcciones.md#c1)

### Coeficientes ópticos y de superficie

#### Ecuaciones de partida

| Símbolo | Valor en la tabla | En SI | Dónde entra |
|---|---|---|---|
| $\alpha_c$ | 0.056 cm⁻¹ | 5.6 m⁻¹ | absorción en el sólido (Ecs. 2.1 a 2.3) |
| $\alpha_a$ | 0.22 cm⁻¹ | 22 m⁻¹ | absorción en el fundido (Ec. 2.7) |
| $\varepsilon$ | ~0.92 | no aplica | radiación de la superficie (Ecs. 2.4 y 2.10) |
| $R_r$ | no aparece | no aplica | reflexión en la superficie (Ecs. 2.2, 2.4, 2.10 y 2.11) |

Para qué sirve: reparten el flujo del arco entre lo que se refleja, lo que se absorbe en volumen y lo que la superficie emite.

#### Estado y análisis

**Estado: Ambiguo**

**S1.6 · Falta el coeficiente de reflexión**

$R_r$ aparece en cuatro ecuaciones, pero no está en la Tabla 2.1 ni en el texto del capítulo. Sin él el modelo no se puede reproducir exactamente.

**S1.7 · La absorción en volumen es despreciable**

La profundidad de penetración es $1/\alpha$: 18 cm en el sólido y 4.5 cm en el fundido. En la capa que se calienta durante un pulso, del orden de 1 µm, se absorbe una fracción $\alpha \cdot 1\ \mu\text{m}$:

| Fase | Fracción absorbida en 1 µm |
|---|---|
| Sólido | 5.6×10⁻⁶ |
| Fundido | 2.2×10⁻⁵ |

En la práctica toda la energía del arco entra por la superficie. Esto importa en el Paso 3 (calentamiento sin fusión, Ecs. 2.1 a 2.5), donde la energía aparece a la vez como flujo superficial y como fuente en volumen.

**S1.8 · Errata en la tabla**

La fila de $\alpha_a$ dice "Absorption system" en lugar de "Absorption coefficient".

### Calores latentes y cinética

#### Ecuaciones de partida

| Símbolo | Valor | Significado |
|---|---|---|
| $H_m$ | 5.86×10⁴ J/kg | calor latente de fusión |
| $H_p$ | $1.774\times10^{6} - 279.2T$ J/kg | energía de despolimerización por unidad de masa |
| $E_T$ | 3.473 MJ/kg | energía de activación |
| $A_p$ | 3.1×10¹⁹ s⁻¹ | factor de frecuencia |
| $B_p$ | 41 769 K | temperatura de activación |

Wu relaciona la temperatura de activación con la energía de activación mediante la Ec. 2.9:

$$B_p = \frac{E_T}{R}, \qquad R = 83.14\ \text{J/(kg·K)}$$

Para qué sirve: $H_m$ entra en la interfaz entre sólido y fundido (Ecs. 2.11 y 2.12) y $H_p$, $A_p$ y $B_p$ en la despolimerización (Ecs. 2.8 y 2.15).

#### Estado y análisis

**Estado: Correcto**

**S1.9 · Consistencia de la cinética**

$$\frac{E_T}{R} = \frac{3.473\times10^{6}}{83.14} = 41 773\ \text{K}$$

Coincide con $B_p$ = 41 769 K con una diferencia de 0.01 %. La constante $R$ = 83.14 J/(kg·K) está por unidad de masa: es la constante universal, 8.314 J/(mol·K), dividida entre la masa molar del C₂F₄, 0.100 kg/mol.

**S1.10 · Energía de despolimerización**

$H_p$ es positiva en todo el rango del modelo: 1.61×10⁶ J/kg en 600 K y 1.37×10⁶ J/kg en 1439 K.

### Parámetros del circuito

#### Ecuaciones de partida

| Símbolo | Valor | Significado |
|---|---|---|
| $w$ | 15 mm | ancho de los electrodos |
| $h$ | 45 mm | separación de los electrodos |
| $C$ | 12 µF | capacitancia |
| $V_0$ | 1500 V | voltaje de carga |
| $R_{eq}$ | 25.28 mΩ | resistencia equivalente del circuito |
| $L_{eq}$ | 51.33 nH | inductancia equivalente del circuito |

Para qué sirve: definen la descarga y, con ella, el flujo de calor $I_0(t)$.

#### Estado y análisis

*Fila de definiciones: estos valores se revisan en el Paso 2 (fuente de calor).*

> **Resultado del paso 1:** las propiedades están completas salvo $R_r$; la cinética es consistente ($B_p = E_T/R$), pero la densidad de referencia no coincide con la función del sólido de la misma tabla y las funciones del fundido se usan hasta 1439 K sin rango de validez declarado. Estado global: Ambiguo: no hay errores, pero sí datos sin fuente o sin rango declarado (S1.1, S1.5 y S1.6).
>
> **Con este resultado →** tengo los coeficientes de todas las ecuaciones. El siguiente paso es la fuente de calor: cómo el circuito de la Tabla 2.1 se convierte en el flujo $I_0(t)$ que recibe la superficie.


---

## Paso 2: Fuente de calor

**Pregunta:** ¿cómo convierte Wu la descarga del circuito en el flujo de calor $I_0(t)$ que recibe la superficie del PTFE?

**Viene de:** p. 30 (texto debajo de la Ec. 2.29), Tabla 2.1 (parámetros del circuito) y sección 2.3.2 (efecto de la inductancia). $I_0(t)$ entra en las Ecs. 2.2 a 2.4, 2.7 y 2.10.

### Circuito equivalente

#### Ecuaciones de partida

Wu escribe: "The discharge process of a PPT can be equivalent to that of an RLC circuit" (p. 30). Los parámetros están en la Tabla 2.1:

| Símbolo | Valor | Significado |
|---|---|---|
| $C$ | 12 µF | capacitancia del banco |
| $V_0$ | 1500 V | voltaje de carga |
| $R_{eq}$ | 25.28 mΩ | resistencia equivalente del circuito |
| $L_{eq}$ | 51.33 nH | inductancia equivalente del circuito |

Wu no escribe la ecuación del circuito. La que corresponde a un RLC serie con el condensador cargado a $V_0$ es

$$L_{eq}\frac{dI}{dt} + R_{eq} I + \frac{q}{C} = 0, \qquad I = -\frac{dq}{dt}, \qquad q(0) = C V_0,\ \ I(0) = 0$$

y su solución, con $\alpha = R_{eq}/(2L_{eq})$, $\omega_0 = 1/\sqrt{L_{eq}C}$ y $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$, es

$$I(t) = \frac{V_0}{L_{eq}\omega_d} e^{-\alpha t}\sin(\omega_d t), \qquad V_C(t) = V_0 e^{-\alpha t}\left[\cos(\omega_d t) + \frac{\alpha}{\omega_d}\sin(\omega_d t)\right]$$

![Anatomía de la descarga: el circuito RLC, el arco y la energía que llega a la superficie](../animaciones/paso2_circuito.svg)

Para qué sirve: da la corriente $I(t)$ y el voltaje $V(t)$ con los que Wu calcula el flujo de calor.

#### Estado y análisis

**Estado: Ambiguo**

**S2.1 · Las ecuaciones del circuito no están escritas**

Wu dice que la descarga equivale a un RLC, pero no escribe la ecuación, la solución ni las condiciones iniciales. Uso el RLC serie estándar con el condensador cargado a $V_0$; con él reproduzco la forma del flujo de la Fig. 2.8 (fila siguiente), así que es probable que sea el mismo.

**S2.2 · Qué tipo de descarga da el circuito**

| Magnitud | Valor |
|---|---|
| energía almacenada $E_0 = \tfrac{1}{2}CV_0^2$ | 13.5 J |
| amortiguamiento $\zeta = \alpha/\omega_0$ | 0.19 (subamortiguado: la corriente oscila) |
| período de oscilación | 5.0 µs |
| corriente máxima | 17.5 kA a 1.1 µs |

*La idea.* Con $\zeta < 1$ la corriente no se apaga de una vez: cambia de signo varias veces mientras se amortigua. Por eso el flujo de la Fig. 2.8 tiene varios lóbulos y la descarga dura unos 15 µs.

**S2.3 · Resistencia e inductancia constantes**

En un PPT real la lámina de plasma se mueve y la masa ablacionada cambia su resistencia y su inductancia. Wu las mantiene constantes, que es el acoplamiento en un solo sentido del Paso 0 (S0.11).

### Flujo de calor a la superficie

#### Ecuaciones de partida

Wu escribe (p. 30): "According to the study results of Alexeev et al. [9], 5% of the input PPT discharge channel energy $E_{tr}$ is taken as the interaction energy between the PPT discharge arc and the propellant surface, and the ablated end surface of the propellant has an area $A_g = hw$. Then,"

$$I_0 = \frac{0.05~V(t)~I(t)}{A_g}$$

| Símbolo | Valor | Significado |
|---|---|---|
| $V(t)$ | no se define | voltaje |
| $I(t)$ | del circuito | corriente de descarga |
| $A_g = hw$ | 45 mm × 15 mm = 6.75 cm² | área de la cara expuesta |
| 0.05 | Alexeev et al. (2003), ref. [9] | fracción de la energía que llega a la superficie |

Para qué sirve: es el flujo de calor que entra por la superficie en las condiciones de frontera de la etapa de calentamiento (Ec. 2.4) y de cambio de fase (Ec. 2.10).

#### Estado y análisis

**Estado: Ambiguo**

**S2.4 · ¿Qué voltaje es $V(t)$?**

Wu no lo define. Hay dos lecturas posibles: el voltaje del condensador $V_C(t)$, que sale directamente del RLC, o el voltaje del arco entre los electrodos, que el modelo no calcula.

**S2.5 · El producto $V_C I$ cambia de signo**

*La idea.* $V_C I$ es la potencia que entrega el condensador. Cuando es negativa, la energía vuelve al condensador desde la inductancia; no es energía que llegue al arco. Con los datos de la Tabla 2.1, $V_C I$ es negativo el 44 % del tiempo. Un flujo de calor negativo no tiene sentido físico, así que para usarlo hay que tomar su valor absoluto o anularlo.

**S2.6 · La Fig. 2.8 corresponde a $0.05~|V_C I|/A_g$**

Calculé el flujo de las dos formas y comparé los máximos de cada lóbulo con la Fig. 2.8:

| Lóbulo | Fig. 2.8 (lectura visual) | $0.05~\lvert V_C I\rvert/A_g$ | $0.05~I^2R_{eq}/A_g$ |
|---|---|---|---|
| 1 | ~1.1×10⁹ W/m², ~0.7 µs | 1.14×10⁹ W/m², 0.61 µs | 0.57×10⁹ W/m², 1.10 µs |
| 2 | ~0.38×10⁹ | 0.41×10⁹ | 0.17×10⁹ |
| 3 | ~0.30×10⁹ | 0.33×10⁹ | 0.05×10⁹ |
| 4 | ~0.10×10⁹ | 0.12×10⁹ | 0.01×10⁹ |
| 5 | ~0.09×10⁹ | 0.10×10⁹ | no aplica |

Con $|V_C I|$ coinciden el máximo, el instante del máximo y el patrón de lóbulos de a pares con alturas parecidas. Con $I^2R_{eq}$ el máximo sale a la mitad y los lóbulos son la mitad de frecuentes. Concluyo que Wu usó el voltaje del condensador y el valor absoluto, aunque no lo diga.

**S2.7 · Con esa lectura, la fracción real no es 5 %**

| Integral sobre la descarga | Valor |
|---|---|
| $\int V_C I~dt$ (energía que sale del condensador) | 13.5 J $= E_0$ |
| $\int \lvert V_C I\rvert~dt$ | 24.5 J |
| energía que recibe la superficie con $0.05~\lvert V_C I\rvert$ | 1.23 J, es decir **9.1 % de $E_0$** |
| energía que recibe la superficie con $0.05~I^2R_{eq}$ | 0.675 J, es decir 5 % de $E_0$ |

Al tomar el valor absoluto, la energía que vuelve al condensador se cuenta como si llegara al arco. El resultado es que la superficie recibe el 9.1 % de la energía almacenada, no el 5 % que Wu declara. La lectura $I^2R_{eq}$, la potencia que se disipa en la resistencia del circuito, conserva exactamente el 5 %.

**S2.8 · De dónde sale el 5 %**

El valor viene de mediciones de Alexeev et al. (2003) en otro propulsor. Wu lo aplica sin discutir si vale para su geometría y su circuito.

[Ver simulación del Paso 2](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso2_fuente.ipynb)

[Ver corrección propuesta C2](02_correcciones.md#c2)

### Efecto de la inductancia

#### Ecuaciones de partida

En la sección 2.3.2 Wu repite el cálculo con $L_{eq}$ = 4, 24 y 44 nH, con los demás parámetros iguales, y afirma que "as the circuit inductance decreases, the damping of the discharge circuit increases, the peak heat flux increases, the oscillation decreases, and the energy is released rapidly" (Fig. 2.11).

Para qué sirve: muestra cómo cambia la ablación con la forma de la descarga (Paso 11, resultados).

#### Estado y análisis

**Estado: Correcto**

**S2.9 · Las tendencias son las del RLC**

| $L_{eq}$ | $\zeta$ | Período | Máximo de $0.05\lvert V_C I\rvert/A_g$ |
|---|---|---|---|
| 4 nH | 0.69 | 1.9 µs | 3.1×10⁹ W/m² |
| 24 nH | 0.28 | 3.5 µs | 1.6×10⁹ W/m² |
| 44 nH | 0.21 | 4.7 µs | 1.2×10⁹ W/m² |
| 51.33 nH | 0.19 | 5.0 µs | 1.1×10⁹ W/m² |

Como $\zeta = (R_{eq}/2)\sqrt{C/L_{eq}}$, al bajar la inductancia sube el amortiguamiento y el máximo del flujo. El valor de 3.1×10⁹ W/m² para 4 nH coincide con la Fig. 2.11 (unos 3×10⁹ W/m²). Con $C$ y $V_0$ fijos, la energía almacenada es la misma en los cuatro casos, como dice Wu.

> **Resultado del paso 2:** el circuito es un RLC subamortiguado ($\zeta$ = 0.19, 13.5 J). El flujo de la Fig. 2.8 corresponde a $0.05~|V_C I|/A_g$, que entrega a la superficie el 9.1 % de la energía almacenada en lugar del 5 % declarado. Estado global: Ambiguo, porque Wu no define $V(t)$ ni escribe las ecuaciones del circuito (S2.1 y S2.4).
>
> **Con este resultado →** tengo el flujo $I_0(t)$ que entra por la superficie. El siguiente paso es la primera etapa: cómo se calienta el sólido antes de fundirse (Ecs. 2.1 a 2.5).


---

## Paso 3: Calentamiento sin fusión

**Pregunta:** ¿cómo se calienta el sólido desde que empieza la descarga hasta que la superficie llega a la temperatura de fusión?

**Viene de:** sección 2.1.1, Ecs. 2.1 a 2.5 (pp. 23 a 24) y Fig. 2.2. Usa las propiedades del sólido (Paso 1) y el flujo $I_0(t)$ (Paso 2).

El diagrama resume el origen de dos de los errores de este paso: Wu mide $x$ desde la cola en sus figuras, pero escribe algunas ecuaciones para una profundidad medida desde la superficie hacia adentro (S3.1 y S3.4).

![Las dos convenciones del eje que mezclan las Ecs. 2.1 a 2.4](../animaciones/paso3_convencion.svg)

### Absorción en volumen

#### Ecuaciones de partida

Wu supone que una parte del flujo del arco penetra en el sólido y se atenúa según la ley de Beer-Lambert:

$$\frac{dI(x)}{dx} = -\alpha_c I(x) \qquad \text{(Ec. 2.1)}$$

y, con la condición $I(s) = (1-R_r) I_0$ en la superficie, escribe la solución

$$I(x) = (1-R_r) I_0~e^{-\alpha_c (s-x)} \qquad \text{(Ec. 2.2)}$$

| Símbolo | Significado |
|---|---|
| $I(x)$ | flujo que llega a la posición $x$ |
| $\alpha_c$ | coeficiente de absorción del sólido, 5.6 m⁻¹ (Paso 1) |
| $R_r$ | coeficiente de reflexión de la superficie (no reportado, S1.6) |

**Cómo se ve el error.** Arriba, el flujo que da la Ec. 2.2; abajo, el que da la Ec. 2.1 si se resuelve tal como está escrita:

![La Ec. 2.2 da un flujo que se debilita; la Ec. 2.1 resuelta como está escrita da un flujo que crece](../animaciones/paso3_error_absorcion.svg)

Para qué sirve: da la energía absorbida por unidad de volumen, que entra como fuente en la conducción (Ec. 2.3).

#### Estado y análisis

**Estado: Error**

**S3.1 · La Ec. 2.2 no es la solución de la Ec. 2.1**

*Dónde está el error, paso a paso.* Si la Ec. 2.2 fuera la solución de la Ec. 2.1, al derivarla tendría que salir la Ec. 2.1. Lo compruebo en cuatro pasos.

*Paso 1.* Escribo la Ec. 2.2 separando el exponente:

$$I(x) = (1-R_r) I_0~e^{u}, \qquad u = -\alpha_c (s-x)$$

*Paso 2.* Derivo el exponente respecto a $x$. Como $s$ es constante, la derivada de $(s-x)$ es $-1$:

$$\frac{du}{dx} = -\alpha_c \cdot (-1) = +\alpha_c$$

*Paso 3.* Aplico la regla de la cadena:

$$\frac{dI}{dx} = (1-R_r) I_0~e^{u} \cdot \frac{du}{dx} = +\alpha_c~I(x)$$

*Paso 4.* Comparo con la Ec. 2.1, que dice:

$$\frac{dI}{dx} = -\alpha_c~I(x)$$

Los signos no coinciden. El error aparece en el paso 2: el término $(s-x)$ aporta un signo menos que la Ec. 2.1 no tiene en cuenta.

*Qué da la Ec. 2.1 si se resuelve tal como está.* Separo variables e integro desde la superficie:

$$\frac{dI}{I} = -\alpha_c~dx \quad\Rightarrow\quad I(x) = (1-R_r) I_0~e^{+\alpha_c (s-x)}$$

Con cada solución, el flujo a dos profundidades es:

| Posición | Ec. 2.2 (correcta) | Ec. 2.1 tal como está |
|---|---|---|
| superficie, $s - x = 0$ | $1.000~I(s)$ | $1.000~I(s)$ |
| 1 cm adentro | $0.946~I(s)$ | $1.058~I(s)$ |

Con la Ec. 2.1 el flujo sería mayor adentro que en la superficie: saldría más energía de la que entra.

*Por qué pasa.* La Ec. 2.2 usa $x$ desde la cola, como la figura. La Ec. 2.1 está escrita para una profundidad $z = s - x$ que crece hacia adentro, en la que $dI/dz = -\alpha_c I$ sí es correcta (diagrama del inicio del paso). El texto incluso llama a $x$ "depth".

*Qué afecta.* Nada numérico si el código usó la Ec. 2.2, que es la que aparece dentro de la Ec. 2.3. Es un error de escritura.

[Ver corrección C3](02_correcciones.md#c3)

### Conducción en el sólido

#### Ecuaciones de partida

$$\rho_c(T) C_c(T) \frac{\partial T_c}{\partial t} = \frac{\partial}{\partial x}\left(k_c(T) \frac{\partial T_c}{\partial x}\right) + (1-R_r)\alpha_c I_0~e^{-\alpha_c (s-x)} \qquad \text{(Ec. 2.3)}$$

| Término | Qué representa |
|---|---|
| $\rho_c C_c~\partial T/\partial t$ | energía que se acumula al calentar el sólido |
| $\partial/\partial x~(k_c~\partial T/\partial x)$ | calor que llega por conducción |
| $(1-R_r)\alpha_c I_0~e^{-\alpha_c(s-x)}$ | energía del arco absorbida en volumen (Ecs. 2.1 a 2.2) |

Para qué sirve: da el perfil de temperatura del sólido $T_c(x,t)$ durante la etapa 1, y también en la etapa 2 para la parte que sigue sólida.

#### Estado y análisis

**Estado: Correcto**

**S3.2 · La fuente es coherente con la Ec. 2.2**

La energía absorbida por unidad de volumen es la que pierde el flujo al avanzar, $\alpha_c I(x)$, que con la Ec. 2.2 es exactamente el último término. La ecuación es consistente con la forma correcta de la absorción.

**S3.3 · La fuente en volumen no cambia el resultado**

Con $\alpha_c$ = 5.6 m⁻¹, en la capa que se calienta (unas décimas de µm) se absorbe una fracción del orden de 10⁻⁶ del flujo (S1.7). En mi simulación de la etapa 1 el tiempo hasta 600 K es el mismo con la fuente y sin ella. La ecuación es no lineal por las propiedades (S1.2) y se resuelve numéricamente.

### Condición en la superficie

#### Ecuaciones de partida

$$-k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 \qquad \text{(Ec. 2.4)}$$

| Término | Qué representa |
|---|---|
| $(1-R_r) I_0$ | flujo del arco que entra por la superficie |
| $\sigma\varepsilon T_s^4$ | radiación que emite la superficie |

**Cómo se ve el error de signo.** Los dos lados de la Ec. 2.4 evaluados en el instante en que la superficie llega a 600 K:

![Los dos lados de la Ec. 2.4 tienen signo opuesto](../animaciones/paso3_error_signo.svg)

**Cómo se ve el doble conteo.** El balance de energía de la barra:

![La barra recibe más energía de la que llega del arco](../animaciones/paso3_error_energia.svg)

Para qué sirve: es la entrada de energía del modelo durante la etapa 1.

#### Estado y análisis

**Estado: Error**

**S3.4 · Los dos lados de la Ec. 2.4 tienen signo opuesto**

*Dónde está el error, paso a paso.*

1. Con $x$ desde la cola, la superficie es la parte más caliente: la temperatura **sube** al acercarse a $x = s$. Entonces $\partial T/\partial x > 0$ en la superficie.
2. El lado izquierdo de la Ec. 2.4 es $-k_c~\partial T/\partial x$: un número positivo ($k_c$) por otro positivo ($\partial T/\partial x$), con un signo menos delante. **Es negativo.**
3. El lado derecho es $(1-R_r) I_0 - \sigma\varepsilon T_s^4$: el flujo del arco, del orden de 10⁹ W/m², menos una radiación de unos 10³ W/m². **Es positivo.**
4. Una ecuación con un lado negativo y otro positivo no se puede cumplir.

*Con números.* Cuando la superficie llega a 600 K (t = 0.25 µs, simulación del Paso 3), $k_c$ = 0.42 W/(m·K) y $\partial T/\partial x$ = +1.7×10⁹ K/m:

| Lado | Cálculo | Valor |
|---|---|---|
| izquierdo | $-(0.42)(+1.7\times10^{9})$ | −7.1×10⁸ W/m² |
| derecho | $(1-R_r) I_0 - \sigma\varepsilon T_s^4$ con $R_r = 0$ | +7.1×10⁸ W/m² |

Es el mismo número con el signo cambiado: la ecuación correcta es la que tiene $+k_c~\partial T/\partial x$.

*Por qué pasa.* Por la ley de Fourier, $q = -k~\partial T/\partial x$ es el flujo en la dirección $+x$, hacia la superficie. El calor que entra va hacia la cola, en la dirección $-x$, así que su valor es $+k~\partial T/\partial x$. Con la profundidad $z$ que crece hacia adentro, el calor que entra sí es $-k~\partial T/\partial z$: la Ec. 2.4 está escrita para esa coordenada. Gatsonis et al. (2007, p. 6), de donde viene esta condición, lo aclaran con una convención explícita: el flujo aplicado es "negative when directed into the Teflon domain". Wu copia la ecuación sin esa aclaración y con el eje de su Fig. 2.2.

**S3.5 · La energía del arco entra dos veces**

*Dónde está el error, paso a paso.* Integro la Ec. 2.3 sobre toda la barra, de $x = 0$ a $x = s$, para ver cuánta energía gana por unidad de área. El balance queda:

$$\frac{dE}{dt} = Q_{ext} + Q_{vol}$$

Cada término significa:

| Término | Expresión | Qué es |
|---|---|---|
| $E$ | $\int_0^s \rho_c C_c T~dx$ | energía de la barra |
| $Q_{ext}$ | $\big[k_c~\partial T/\partial x\big]_0^s$ | lo que entra por los extremos |
| $Q_{vol}$ | $\int_0^s (1-R_r)\alpha_c I_0~e^{-\alpha_c (s-x)}~dx$ | lo que aporta la fuente en volumen |

*Paso 1.* Por los extremos: en la cola no entra nada (Ec. 2.5), y en la superficie entra lo que fija la Ec. 2.4 corregida (C3):

$$Q_{ext} = (1-R_r) I_0 - \sigma\varepsilon T_s^4$$

*Paso 2.* La fuente en volumen se integra directamente:

$$Q_{vol} = (1-R_r) I_0~\left(1 - e^{-\alpha_c s}\right)$$

*Paso 3.* Sumo los dos términos, sin la radiación, que es despreciable (S3.6):

$$\frac{dE}{dt} = (1-R_r) I_0~\left[1 + \left(1 - e^{-\alpha_c s}\right)\right]$$

*Paso 4.* Del arco solo llega $(1-R_r) I_0$. Por lo tanto, el término $\left(1 - e^{-\alpha_c s}\right)$ es energía que no existe: es la parte del flujo que ya entró por la superficie y se vuelve a sumar en volumen.

*Cuánto.* Wu no da el largo de la barra (S0.2):

| Largo de la barra | Energía que recibe la barra | Sobrante |
|---|---|---|
| 1 cm | 105.4 % de lo que llega | 5.4 % |
| 3 cm | 115.5 % de lo que llega | 15.5 % |

*Por qué casi no cambia la temperatura de la superficie.* El sobrante se reparte en centímetros de barra, mientras que el calentamiento de un pulso ocurre en décimas de µm. En la simulación del Paso 3 el tiempo hasta 600 K es el mismo con la fuente y sin ella. Lo que falla es la conservación de la energía.

*De dónde viene.* La absorción en volumen viene del modelo de Arai, donde una parte del flujo es radiación que penetra y no se cuenta además en la superficie. Gatsonis et al. (2007) no incluyen absorción en volumen. Wu combina las dos cosas: la condición de superficie de Gatsonis con la fuente en volumen de Arai.

**S3.6 · La radiación es despreciable**

A 600 K la superficie emite $\sigma\varepsilon T^4$ = 6.8×10³ W/m², contra un flujo del arco del orden de 10⁹ W/m²: unas 10⁵ veces menos.

[Ver corrección C3](02_correcciones.md#c3)

[Ver corrección C4](02_correcciones.md#c4)

### Cola de la barra

#### Ecuaciones de partida

$$-k_c \left.\frac{\partial T_c}{\partial x}\right|_{x=0} = 0 \qquad \text{(Ec. 2.5)}$$

Para qué sirve: cierra el problema en el otro extremo de la barra.

#### Estado y análisis

**Estado: Correcto**

**S3.7 · La cola no influye en un pulso**

Un flujo nulo es nulo en cualquier convención, así que el signo no importa aquí. En un pulso el calor penetra unas décimas de µm, mucho menos que el largo de la barra, y la cola no se entera. Gatsonis et al. (2007) usan en cambio un disipador de calor en la cola, que importa al simular muchos pulsos seguidos.

### Condición inicial y duración de la etapa

#### Ecuaciones de partida

Wu dice que "the initial value of the temperature at any point in the propellant is obtained from the final temperature distribution in the first stage" para la etapa 2, pero no da la temperatura inicial de la etapa 1. En los resultados afirma que la superficie llega a 600 K "after a relaxation time of approximately 0.5 µs" (p. 31).

Para qué sirve: fija cuándo empieza la fusión y, con ella, la ablación.

#### Estado y análisis

**Estado: Ambiguo**

**S3.8 · No hay temperatura inicial declarada**

Solo la validación usa $T_0$ = 300 K. Supongo el mismo valor para la simulación.

**S3.9 · El tiempo de 0.5 µs depende de $R_r$, que no está reportado**

Simulé la etapa 1 con las propiedades del sólido de la Tabla 2.1, $T_0$ = 300 K y el flujo del Paso 2:

| Flujo | $R_r$ | Tiempo hasta 600 K |
|---|---|---|
| $0.05~\lvert V_C I\rvert/A_g$ (lectura de Wu) | 0 | 0.25 µs |
| $0.05~\lvert V_C I\rvert/A_g$ | 0.6 | 0.53 µs |
| $0.05~I^2 R_{eq}/A_g$ (C2) | 0 | 0.75 µs |

Con la lectura del flujo que reproduce la Fig. 2.8, llegar a 600 K en 0.5 µs exige $R_r \approx 0.6$. Sin el valor de $R_r$ no se puede confirmar. Al empezar la fusión, el calor ha penetrado unas 0.3 µm.

[Ver simulación del Paso 3](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso3_calentamiento.ipynb)

> **Resultado del paso 3:** la conducción en el sólido (Ec. 2.3) y la cola adiabática (Ec. 2.5) son correctas, pero las Ecs. 2.1 y 2.4 están escritas en una convención del eje distinta a la de la figura y de la Ec. 2.2, y la energía absorbida en volumen se cuenta dos veces. Estado global: Error (S3.1, S3.4 y S3.5), con efecto numérico pequeño.
>
> **Con este resultado →** sé cómo llega el sólido a la temperatura de fusión. El siguiente paso es la etapa de cambio de fase: conducción en el fundido y despolimerización (Ecs. 2.6 a 2.10).

---

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039. Referencia [9] de Wu; no consultado.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227, 43rd AIAA/ASME/SAE/ASEE Joint Propulsion Conference.
- Clark, B. L. (1971). An experimental and analytical investigation of Teflon ablation heat transfer parameters by the method of nonlinear estimation. Cornell University. Citado a través de Gatsonis et al. (2007).
- Arai, N. (1979). Transient ablation of Teflon in intense radiative and convective environments. AIAA Journal, 17(6), 634 a 640. Referencia [10] de Wu, impresa como "Aral N."; no consultado.
- Arai, N. (1979). An analytical investigation of the transient ablation of Teflon in convective and radiative environments. Institute of Space and Aeronautical Science, University of Tokyo. Referencia [11] de Wu; no consultado.

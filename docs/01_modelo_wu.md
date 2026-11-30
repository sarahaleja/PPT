# Modelo de ablación por arco del PTFE — Wu et al. (2025), capítulo 2

Reconstrucción paso a paso del modelo de ablación por arco del PTFE de Wu et al. (2025),
*Numerical Simulation of Pulsed Plasma Thruster*, capítulo 2 (pp. 21–37). En cada paso se
registran las ecuaciones tal como las plantean los autores, sus supuestos, el tratamiento de
las fronteras y el estado de la verificación.

Ecuaciones originales: Wu, J. et al. (2025), Springer, https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).

---

## Paso 0 — Escenario y supuestos globales

**Pregunta:** ¿qué decide Wu et al. sobre el sistema antes de escribir la primera ecuación?

**Viene de:** capítulo 2, introducción y sección 2.1 (pp. 21–23).

### Dominio y geometría

#### Ecuaciones de partida

El propelente es una barra de PTFE cuya cara expuesta recibe el arco. El modelo es unidimensional a lo largo del eje de la barra:

| Símbolo | Significado |
|---|---|
| $x$ | posición a lo largo de la barra |
| $x = 0$ | cola de la barra (extremo opuesto al arco) |
| $x = s(t)$ | superficie ablacionada (cara expuesta al arco) |
| $x = s_m(t)$ | interfaz sólido-fundido; aparece en la etapa de cambio de fase (Paso 4, Ecs. 2.6–2.10) |
| $A_g = h w$ | área de la cara expuesta: separación $h$ por ancho $w$ de los electrodos |

![Dominio unidimensional: barra de PTFE entre x = 0 y x = s, calentada por el arco en la cara](../animaciones/paso0_dominio.svg)

El arco entrega el mismo flujo en toda la cara, así que la temperatura cambia solo a lo largo de $x$: cualquier corte vertical de la barra tiene la misma temperatura en toda su altura. Por eso basta una coordenada.

Para qué sirve: define dónde se aplican las ecuaciones de conducción del sólido (Ec. 2.3), del fundido (Ec. 2.7) y del enfriamiento (Ecs. 2.16–2.17), y sus condiciones de frontera.

#### Estado y análisis

**Estado: Ambiguo**

**S0.1 · Modelo 1D**

Reducir el problema a 1D supone que el flujo de calor es **uniforme sobre toda la cara** $A_g$. Wu no lo declara de forma explícita. En un PPT real la corriente se concentra cerca de los electrodos y la erosión de la cara no es pareja, así que el modelo describe una **cara promedio**.

**S0.2 · Longitud de la barra**

Wu llama $s$ a la longitud del propelente, pero no reporta su valor. Para el problema térmico no importa mientras la barra sea mucho más larga que la capa calentada (del orden de 1 µm en un pulso), pero sí define la malla del sólido (Paso 9, malla, Ec. 2.22).

**S0.3 · Convención del eje**

En las Figs. 2.2–2.4, $x$ crece desde la cola hacia el arco. Reviso en el Paso 3 (calentamiento sin fusión) si las condiciones de frontera, Ecs. 2.4 y 2.5, usan la misma convención.

### El material

#### Ecuaciones de partida

Wu describe el PTFE con estos datos:

| Propiedad | Valor según Wu |
|---|---|
| Fórmula de la unidad repetitiva | C₂F₄ |
| Energía del enlace C–F | 466 kJ/mol |
| Conductividad térmica | 0.24 W/(m·K) |
| Temperatura de fusión $T_m$ | 600 K |
| Viscosidad del fundido | 10¹¹–10¹² Pa·s |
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
| 1. Calentamiento | descarga activa, $T_s < T_m$ | el sólido se calienta sin fundirse | Paso 3: Ecs. 2.1–2.5 |
| 2. Cambio de fase | descarga activa, $T_s \ge T_m$ | coexisten sólido y fundido; el fundido se despolimeriza | Pasos 4, 5 y 6: Ecs. 2.6–2.15 |
| 3. Enfriamiento natural | descarga terminada, $I_0 = 0$ | el fundido caliente sigue ablando (retardo de ablación) | Paso 7: Ecs. 2.16–2.20 |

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

Suponer que el C₂F₄ sale apenas se forma equivale a suponer que su transporte hasta la superficie es instantáneo. Wu no lo plantea como supuesto, aunque decide cuánta masa sale y cuándo. Lo evalúo en el Paso 6 (flujo másico y recesión, Ecs. 2.14–2.15).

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

## Paso 1 — Propiedades del PTFE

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
| las seis, con otros subíndices | Ecs. 2.16–2.20 (enfriamiento) y Ecs. 2.25–2.26 (coordenadas transformadas) |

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

![Propiedades del PTFE según la Tabla 2.1 de Wu et al. entre 300 y 1500 K](../figuras/paso1_propiedades.png)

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
| $\lambda_a$ (parábola) | mínimo en 1203 K y después la conductividad sube | **sí**, cae dentro de 600–1439 K |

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

*Qué dice la resolución.* En la sección de resultados (2.3, Figs. 2.8–2.14) Wu no vuelve a mencionar la densidad. Que la recesión de la Fig. 2.10 se calculó con 1933 kg/m³ es una inferencia a partir de la Ec. 2.14 y la Tabla 2.1, no algo que los autores confirmen.

*Qué afecta en los cálculos.* $\rho_{ref}$ solo entra en la recesión, $v = -\dot m/\rho_{ref}$:

| Resultado | ¿Cambia con $\rho_{ref}$? |
|---|---|
| temperatura $T(x,t)$ | prácticamente no |
| flujo másico $\dot m$ y masa ablacionada por pulso | no: la Ec. 2.15 usa $\rho_a$ |
| velocidad de recesión y retroceso de la superficie | sí: con 1933 sale 12 % mayor que con 2168 |
| posición de la superficie en la simulación | casi nada: el retroceso es del orden de 0.1 µm frente a una capa fundida de 1–2 µm |

La masa ablacionada, que es la que importa para el empuje, no cambia. Lo que cambia es cuánta barra se consume por pulso, que sirve para estimar cuántos disparos aguanta el propelente.

*Por qué queda como Ambiguo y no como Error.* El mismo valor de 1933 kg/m³ aparece como densidad de referencia en las tablas de parámetros de los capítulos 3 y 5, así que es un valor elegido a propósito y no una errata. Lo que Wu no explica es de dónde sale ni por qué no coincide con su propia función del sólido a 298 K.

[Ver corrección propuesta C1](02_correcciones.md#c1)

### Coeficientes ópticos y de superficie

#### Ecuaciones de partida

| Símbolo | Valor en la tabla | En SI | Dónde entra |
|---|---|---|---|
| $\alpha_c$ | 0.056 cm⁻¹ | 5.6 m⁻¹ | absorción en el sólido (Ecs. 2.1–2.3) |
| $\alpha_a$ | 0.22 cm⁻¹ | 22 m⁻¹ | absorción en el fundido (Ec. 2.7) |
| $\varepsilon$ | ~0.92 | — | radiación de la superficie (Ecs. 2.4 y 2.10) |
| $R_r$ | no aparece | — | reflexión en la superficie (Ecs. 2.2, 2.4, 2.10 y 2.11) |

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

En la práctica toda la energía del arco entra por la superficie. Esto importa en el Paso 3 (calentamiento sin fusión, Ecs. 2.1–2.5), donde la energía aparece a la vez como flujo superficial y como fuente en volumen.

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

Para qué sirve: $H_m$ entra en la interfaz sólido-fundido (Ecs. 2.11 y 2.12) y $H_p$, $A_p$ y $B_p$ en la despolimerización (Ecs. 2.8 y 2.15).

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

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227, 43rd AIAA/ASME/SAE/ASEE Joint Propulsion Conference.
- Clark, B. L. (1971). An experimental and analytical investigation of Teflon ablation heat transfer parameters by the method of nonlinear estimation. Cornell University. Citado a través de Gatsonis et al. (2007).
- Arai, N. (1979). Transient ablation of Teflon in intense radiative and convective environments. AIAA Journal, 17(6), 634–640. Referencia [10] de Wu, impresa como "Aral N."; no consultado.
- Arai, N. (1979). An analytical investigation of the transient ablation of Teflon in convective and radiative environments. Institute of Space and Aeronautical Science, University of Tokyo. Referencia [11] de Wu; no consultado.

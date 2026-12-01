## Paso 0: Formulación del problema y supuestos globales

**Objetivo:** identificar las decisiones de modelado que Wu et al. adoptan antes de formular las ecuaciones: dominio, representación del material, etapas del proceso, mecanismo de pérdida de masa y aporte de energía.

**Referencia en el modelo original:** introducción del capítulo 2 y sección 2.1 (pp. 21 a 23).

### Dominio y geometría

#### Formulación original

El propelente es una barra de PTFE cuya cara expuesta recibe el calor del arco. Wu et al. plantean el problema en una dimensión, a lo largo del eje de la barra:

| Símbolo | Significado |
|---|---|
| $x$ | coordenada a lo largo de la barra |
| $x = 0$ | extremo posterior (cola) de la barra |
| $x = s(t)$ | superficie ablacionada, expuesta al arco |
| $x = s_m(t)$ | interfaz entre sólido y fundido, presente desde la etapa de cambio de fase (Paso 4, Ecs. 2.6 a 2.10) |
| $A_g = h w$ | área de la cara expuesta, igual a la separación $h$ por el ancho $w$ de los electrodos |

![Dominio unidimensional: barra de PTFE entre x = 0 y x = s, calentada por el arco en la cara](../animaciones/paso0_dominio.svg)

La reducción a una dimensión requiere que la densidad de flujo de calor sea uniforme sobre la cara expuesta. En ese caso la temperatura solo varía a lo largo de $x$ y toda sección transversal de la barra es isoterma.

*Función en el modelo.* Define los dominios en que se aplican las ecuaciones de conducción del sólido (Ec. 2.3), del fundido (Ec. 2.7) y de la etapa de enfriamiento (Ecs. 2.16 y 2.17), así como las fronteras en que se imponen sus condiciones.

#### Evaluación

**Clasificación: Supuesto implícito**

**S0.1 · Modelo unidimensional (supuesto implícito)**

Wu et al. no declaran que la densidad de flujo de calor sea uniforme sobre $A_g$, aunque la formulación unidimensional lo exige. En un PPT la corriente tiende a concentrarse cerca de los electrodos y la erosión de la cara no es uniforme; por lo tanto, el modelo describe el comportamiento promedio de la cara.

**S0.2 · Longitud de la barra (información insuficiente)**

El símbolo $s$ designa la longitud del propelente, pero su valor no se reporta. Mientras la barra sea mucho más larga que la capa calentada durante un pulso, del orden de 1 µm, la longitud no afecta la solución térmica; sí interviene en la discretización del sólido (Paso 9, malla, Ec. 2.22).

**S0.3 · Convención del eje (verificada en el Paso 3)**

En las Figs. 2.2 a 2.4 la coordenada $x$ crece desde la cola hacia el arco. La consistencia de las condiciones de frontera con esta convención se examina en el Paso 3 (calentamiento sin fusión, Ecs. 2.4 y 2.5).

### Representación del material

#### Formulación original

Wu et al. describen el PTFE con los siguientes datos:

| Propiedad | Valor según Wu et al. |
|---|---|
| Unidad repetitiva | C₂F₄ |
| Energía del enlace C–F | 466 kJ/mol |
| Conductividad térmica | 0.24 W/(m·K) |
| Temperatura de fusión $T_m$ | 600 K |
| Viscosidad del fundido | 10¹¹ a 10¹² Pa·s |
| Temperatura de disociación de los enlaces C–C | 720 K |

El modelo trata el PTFE como un medio continuo y homogéneo, con propiedades que dependen únicamente de la temperatura (Tabla 2.1, Paso 1). La fusión ocurre de forma nítida a $T_m$ = 600 K: por debajo de esa temperatura el material es un sólido cristalino, y por encima, un fundido que conserva su forma debido a su alta viscosidad.

*Función en el modelo.* Determina qué ecuación de conducción se aplica en cada región y a partir de qué temperatura comienza la despolimerización.

#### Evaluación

**Clasificación: Supuesto explícito**

Los supuestos son coherentes entre sí y están declarados. Sus límites son los siguientes.

**S0.4 · Medio homogéneo (limitación física)**

El PTFE es un polímero semicristalino, con regiones cristalinas y amorfas. El modelo utiliza propiedades efectivas y no distingue entre ambas fases. Como en la ablación por arco el calor ingresa por la superficie, se espera que esta simplificación afecte menos que en procesos con deposición volumétrica de energía; esta expectativa no se evalúa en el capítulo.

**S0.5 · Fusión nítida (limitación física)**

En un polímero semicristalino la fusión se produce en un intervalo de temperatura. El modelo la concentra en 600 K. Dado que la temperatura superficial supera ampliamente ese valor durante la ablación, el efecto sobre la tasa de ablación debería ser pequeño.

**S0.6 · Datos descriptivos (consistencia)**

La energía del enlace C–F, la viscosidad del fundido y la temperatura de disociación caracterizan el material, pero no intervienen en ninguna ecuación del modelo.

### Etapas del proceso de ablación

#### Formulación original

Wu et al. dividen el proceso en tres etapas, definidas por el estado del material y de la descarga:

| Etapa | Condición | Proceso | Ecuaciones de Wu et al. |
|---|---|---|---|
| 1. Calentamiento | descarga activa, $T_s < T_m$ | el sólido se calienta sin fundirse | Paso 3: Ecs. 2.1 a 2.5 |
| 2. Cambio de fase | descarga activa, $T_s \ge T_m$ | coexisten sólido y fundido; el fundido se despolimeriza | Pasos 4, 5 y 6: Ecs. 2.6 a 2.15 |
| 3. Enfriamiento natural | descarga concluida, $I_0 = 0$ | el fundido continúa despolimerizándose (retardo de ablación) | Paso 7: Ecs. 2.16 a 2.20 |

$T_s$ es la temperatura de la superficie ablacionada. La distribución de temperatura al final de cada etapa es la condición inicial de la siguiente.

*Función en el modelo.* Organiza la formulación: cada etapa tiene sus propias ecuaciones de gobierno y condiciones de frontera.

#### Evaluación

**Clasificación: Consistencia**

**S0.7 · Criterio de transición entre etapas (consistencia)**

La transición de la etapa 1 a la 2 está determinada por la temperatura superficial, y la de la 2 a la 3, por el final de la descarga. El criterio es inequívoco y directamente implementable. La etapa 3 es la que permite estudiar el retardo de ablación, uno de los objetivos declarados del capítulo.

### Mecanismo de pérdida de masa

#### Formulación original

Según Wu et al., la ruptura de los enlaces C–C produce moléculas fluorocarbonadas de bajo peso molecular, principalmente monómero C₂F₄. Por su elevada presión de vapor, el monómero "will immediately detach from the PTFE surface to form a high-density gas layer near the PTFE surface" (p. 23), y el proceso no tiene una temperatura umbral definida.

En el modelo, la masa se pierde únicamente por despolimerización del fundido: el flujo másico por unidad de área se obtiene integrando la tasa de Arrhenius sobre la capa fundida (Ec. 2.15). La emisión de partículas se discute de forma cualitativa en los resultados, pero no se modela.

*Función en el modelo.* Justifica que el flujo másico se calcule como la tasa de despolimerización integrada en el fundido (Paso 6, flujo másico y recesión, Ecs. 2.14 y 2.15).

#### Evaluación

**Clasificación: Supuesto implícito**

**S0.8 · Liberación inmediata del monómero (supuesto implícito)**

Considerar que el C₂F₄ abandona el material en el instante en que se forma equivale a suponer que su transporte hasta la superficie es instantáneo frente a su generación. Wu et al. no lo formulan como supuesto, aunque determina cuánta masa abandona el material y en qué momento. Su relevancia se examina en el Paso 6 (flujo másico y recesión, Ecs. 2.14 y 2.15).

**S0.9 · Temperatura de disociación y temperatura de fusión (consistencia física)**

El texto sitúa la disociación de los enlaces C–C en 720 K, mientras que el modelo integra la despolimerización desde $T_m$ = 600 K. La diferencia no tiene consecuencias prácticas. Con los parámetros cinéticos de la Tabla 2.1 ($A_p$ = 3.1×10¹⁹ s⁻¹ y $B_p$ = 41 769 K, que intervienen en la Ec. 2.8), el tiempo característico de reacción, $1/(A_p e^{-B_p/T})$, es de unos 6×10¹⁰ s a 600 K y de unos 5×10⁵ s a 720 K; desciende a 1 ms a 1100 K y a 3 µs a 1300 K. En la escala temporal del pulso, la despolimerización solo es apreciable por encima de unos 1300 K.

**S0.10 · Emisión de partículas (limitación física)**

El capítulo se propone analizar la emisión de partículas, pero el modelo no contiene ningún mecanismo que la produzca. Las conclusiones de los autores al respecto se infieren del espesor de la capa fundida mostrado en las Figs. 2.10 y 2.14 (Paso 11, resultados).

### Aporte de energía y ley de conducción

#### Formulación original

El arco aporta a la superficie una densidad de flujo de calor $I_0(t)$, en W/m². Una fracción se refleja, con coeficiente $R_r$, y otra puede absorberse en el volumen del material, con coeficiente de absorción $\alpha$. Wu et al. definen $I_0 = 0.05~V(t) I(t)/A_g$ (p. 30), expresión que se analiza en el Paso 2. La superficie pierde energía por radiación, $\sigma\varepsilon T_s^4$ (Ecs. 2.4 y 2.10), y la cola de la barra es adiabática (Ec. 2.5). El acoplamiento es unidireccional: la descarga determina $I_0(t)$, pero la masa ablacionada no modifica la descarga. La conducción sigue la ley de Fourier, $q = -k~\partial T/\partial x$.

*Función en el modelo.* Define el aporte y las pérdidas de energía en todas las etapas.

#### Evaluación

**Clasificación: Supuesto implícito**

**S0.11 · Acoplamiento unidireccional (supuesto implícito)**

En un PPT la masa ablacionada modifica la resistencia y la inductancia del plasma y, con ellas, la corriente. El modelo excluye esa retroalimentación. Para estudiar la respuesta del material el desacoplamiento es razonable, pero el $I_0(t)$ resultante no corresponde al de un propulsor en operación. Este punto se retoma en el Paso 2.

**S0.12 · Ley de Fourier (supuesto implícito)**

Wu et al. emplean la ley de Fourier en este capítulo sin discutir su validez, mientras que en el capítulo 3, dedicado a pulsos láser, adoptan una formulación no-Fourier. La elección queda registrada como supuesto del modelo de arco.

> **Síntesis del paso 0:** el modelo describe una cara promedio en una dimensión, con PTFE homogéneo de fusión nítida a 600 K, tres etapas, pérdida de masa exclusivamente como monómero liberado de forma inmediata, aporte de energía impuesto por la descarga y conducción de Fourier. Tres supuestos implícitos condicionan la interpretación de los resultados: la uniformidad del flujo (S0.1), la liberación inmediata del monómero (S0.8) y el acoplamiento unidireccional (S0.11).
>
> **Implicación para el paso siguiente:** con el dominio y los fenómenos definidos, el paso siguiente examina las propiedades del material que alimentan todas las ecuaciones (Tabla 2.1).

---


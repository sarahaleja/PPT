# Modelo de ablación por arco del PTFE: reconstrucción y evaluación crítica de Wu et al. (2025), capítulo 2

Este documento reconstruye el modelo de ablación por arco del PTFE presentado por Wu et al. (2025) en *Numerical Simulation of Pulsed Plasma Thruster*, capítulo 2 (pp. 21 a 37), y evalúa su consistencia matemática y física. El propósito no es enumerar defectos del trabajo original, sino establecer con precisión qué supone el modelo, qué puede reproducirse a partir de lo publicado y dónde se requiere física adicional. Esa base sirve después para construir un modelo de ablación anclado en las propiedades del material.

Cada paso corresponde a una etapa del modelo original. En la columna izquierda se presenta la formulación de Wu et al. tal como aparece en el texto, junto con la función que cumple en el modelo; en la derecha se evalúa esa formulación. Las afirmaciones de los autores se citan con su página; las reconstrucciones, cálculos y simulaciones son propios y se identifican como tales. Las simulaciones pueden ejecutarse en los notebooks enlazados en cada paso.

Cada observación lleva un identificador (S*n*.*k*) y una clasificación:

| Clasificación | Significado |
|---|---|
| Consistencia | la formulación es matemática y físicamente coherente |
| Supuesto explícito | simplificación declarada por los autores |
| Supuesto implícito | simplificación que el modelo adopta sin declararla |
| Información insuficiente | falta un dato o una definición necesaria para reproducir el modelo |
| Limitación física | fenómeno que el modelo no representa; su relevancia depende del dominio de aplicación |
| Inconsistencia matemática | la expresión publicada contradice otra expresión o su propia derivación |
| Inconsistencia física | la formulación viola un principio físico, como la conservación de la energía |
| Pendiente de verificación | interpretación con evidencia a favor que aún no puede confirmarse |

Las inconsistencias se corrigen o se proponen correcciones en el documento de correcciones (C1, C2, ...). Ecuaciones originales: Wu, J. et al. (2025), Springer, https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).

---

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

## Paso 1: Propiedades del PTFE

**Objetivo:** examinar las propiedades del material que Wu et al. introducen en las ecuaciones de gobierno, su origen y su coherencia interna.

**Referencia en el modelo original:** Tabla 2.1 (p. 32). Las propiedades intervienen en las ecuaciones de conducción (Ecs. 2.3, 2.7, 2.16 y 2.17), en las condiciones de frontera (Ecs. 2.4 y 2.10), en la condición de interfaz (Ecs. 2.11 y 2.12) y en la ablación (Ecs. 2.8, 2.14 y 2.15).

### Propiedades térmicas del sólido y del fundido

#### Formulación original

Wu et al. expresan cada propiedad como función de la temperatura $T$, en K. El subíndice $c$ designa el sólido cristalino ($T < T_m$) y el subíndice $a$, el fundido ($T \ge T_m$):

| Propiedad | Fase | Expresión de Wu et al. |
|---|---|---|
| Conductividad, W/(m·K) | sólido | $\lambda_c = (5.023 + 6.11\times10^{-2}T)\times10^{-2}$ |
| | fundido | $\lambda_a = (87.53 - 0.14T + 5.82\times10^{-5}T^2)\times10^{-2}$ |
| Densidad, kg/m³ | sólido | $\rho_c = (2.119 + 7.92\times10^{-4}T - 2.105\times10^{-6}T^2)\times10^{3}$ |
| | fundido | $\rho_a = (2.07 - 7\times10^{-4}T)\times10^{3}$ |
| Calor específico, J/(kg·K) | sólido | $C_c = 514.9 + 1.563T$ |
| | fundido | $C_a = 904.2 + 0.653T$ |

Estas expresiones no son ecuaciones numeradas del texto, sino filas de la Tabla 2.1 ("Calculation parameters"). Intervienen como coeficientes en las ecuaciones numeradas:

| Propiedades | Ecuaciones de Wu et al. en que intervienen |
|---|---|
| $\rho_c$, $C_c$, $\lambda_c$ (sólido) | Ec. 2.3 (conducción en el sólido), Ecs. 2.4 y 2.5 (fronteras) y Ec. 2.11 (interfaz) |
| $\rho_a$, $C_a$, $\lambda_a$ (fundido) | Ec. 2.7 (conducción en el fundido), Ec. 2.10 (frontera), Ec. 2.11 (interfaz) y Ec. 2.15 (flujo másico, solo $\rho_a$) |
| las seis, con otra notación | Ecs. 2.16 a 2.20 (enfriamiento) y Ecs. 2.25 y 2.26 (coordenadas transformadas) |

En el texto la conductividad se denota $k$ y en la tabla, $\lambda$; se trata de la misma propiedad. Su combinación define la difusividad térmica, que gobierna la velocidad con que una perturbación de temperatura penetra en el material:

$$a = \frac{\lambda}{\rho C}$$

Evaluadas en el inicio de su intervalo de uso (de 298 K a la fusión para el sólido, y de la fusión a la temperatura superficial máxima de la Fig. 2.9 para el fundido), las expresiones se comportan como sigue:

| Propiedad | Forma | Valor inicial | Pendiente inicial | Variación en el intervalo |
|---|---|---|---|---|
| $\lambda_c$ | lineal | 0.232 W/(m·K) a 298 K | +6.1×10⁻⁴ W/(m·K²) | +79 % hasta 600 K |
| $\rho_c$ | cuadrática | 2168 kg/m³ a 298 K | −0.46 kg/(m³·K) | −15 % hasta 600 K |
| $C_c$ | lineal | 981 J/(kg·K) a 298 K | +1.56 J/(kg·K²) | +48 % hasta 600 K |
| $\lambda_a$ | cuadrática | 0.245 W/(m·K) a 600 K | −7.0×10⁻⁴ W/(m·K²) | −73 % hasta 1439 K |
| $\rho_a$ | lineal | 1650 kg/m³ a 600 K | −0.70 kg/(m³·K) | −36 % hasta 1439 K |
| $C_a$ | lineal | 1296 J/(kg·K) a 600 K | +0.65 J/(kg·K²) | +42 % hasta 1439 K |

Wu et al. citan la tabla con las referencias [10, 11] del capítulo (p. 31), sin explicar cómo se obtuvieron las expresiones. La referencia [10] aparece impresa como "Aral N." y la [11] como "Arai N."; "Aral" es una errata de "Arai", ya que el mismo artículo (AIAA J. 17(6), 1979) figura como "Arai N." en la referencia 1 del capítulo 3 y como "Arai, Norio" en Gatsonis et al. (2007). En el modelo de Gatsonis et al. (2007), del que deriva la formulación de Wu et al., estas propiedades son funciones lineales en cada fase, construidas a partir de dos valores medidos por Clark (1971). Wu et al. emplean en cambio funciones cuadráticas para $\lambda_a$ y $\rho_c$, cuyo origen no he podido verificar en los trabajos de Arai.

![Anatomía de la barra: dónde actúa cada propiedad de la Tabla 2.1](../animaciones/paso1_anatomia.svg)

*Función en el modelo.* Las propiedades son los coeficientes de todas las ecuaciones de conducción, de frontera y de interfaz.

#### Evaluación

**Clasificación: Información insuficiente**

**S1.1 · Intervalo de validez no declarado (información insuficiente)**

*Fundamento físico.* Una correlación empírica solo describe el material dentro del intervalo de temperatura en que se obtuvieron los datos. Wu et al. no indican ese intervalo y aplican las funciones hasta 1439 K, la temperatura superficial máxima de la Fig. 2.9.

*Evaluación cuantitativa.* La conductividad del fundido es cuadrática con coeficiente positivo en $T^2$; por lo tanto, presenta un mínimo, de 0.033 W/(m·K), a 1203 K, dentro del intervalo simulado. No es posible determinar a partir del texto si ese mínimo representa el comportamiento del PTFE o es un efecto de la forma funcional. La difusividad del fundido se reduce en consecuencia, y con ella la longitud de difusión térmica, del orden de $\sqrt{a t}$:

| T [K] | $\lambda_a$ [W/(m·K)] | $a$ del fundido [m²/s] | Longitud de difusión en 1 µs |
|---|---|---|---|
| 600 | 0.245 | 1.14×10⁻⁷ | 0.34 µm |
| 900 | 0.087 | 4.0×10⁻⁸ | 0.20 µm |
| 1203 | 0.033 | 1.6×10⁻⁸ | 0.13 µm |
| 1439 | 0.066 | 3.4×10⁻⁸ | 0.18 µm |

*Implicaciones sobre el modelo.* Una difusividad menor reduce la conducción hacia el interior y eleva la temperatura superficial. Como la tasa de despolimerización depende exponencialmente de la temperatura (Ec. 2.8), una diferencia de pocos kelvin modifica de forma apreciable la masa ablacionada. Si el mínimo de 1203 K fuera un artefacto de la correlación, el modelo sobrestimaría la temperatura superficial y la ablación. Gatsonis et al. (2007, sec. V.S) señalan además que las propiedades del PTFE a alta temperatura están poco caracterizadas, dependen del método de fabricación y modifican varias veces el flujo másico calculado (su Fig. 16).

**S1.2 · No linealidad de la conducción (consistencia matemática)**

Si $\lambda$, $\rho$ y $C$ fueran constantes, la ecuación de conducción sería lineal: la respuesta térmica sería proporcional al flujo impuesto, admitiría superposición y tendría soluciones analíticas como la Ec. 2.27. Con propiedades dependientes de la temperatura, la Ec. 2.3 adopta la forma

$$\rho(T) C(T) \frac{\partial T}{\partial t} = \frac{\partial}{\partial x}\left(\lambda(T) \frac{\partial T}{\partial x}\right)$$

cuyos coeficientes dependen de la propia incógnita. La ecuación es no lineal y requiere solución numérica. En consecuencia, la validación de Wu et al. con la Ec. 2.27, que supone propiedades constantes, verifica la resolución de la ecuación lineal, pero no la parte no lineal empleada en las simulaciones; este punto se examina en el Paso 10 (validación).

La forma funcional de cada correlación determina además dónde deja de tener significado físico:

| Expresión | Comportamiento | Relevancia en el intervalo del modelo |
|---|---|---|
| $\rho_c$ (cuadrática) | máximo a 188 K | ninguna; el modelo parte de 298 K |
| $\rho_a$ (lineal) | densidad nula a 2957 K | ninguna; el modelo alcanza 1439 K |
| $\lambda_a$ (cuadrática) | mínimo a 1203 K | dentro del intervalo de 600 a 1439 K |

Solo la conductividad del fundido presenta un comportamiento anómalo dentro del intervalo simulado, lo que justifica el análisis de S1.1.

**S1.3 · Discontinuidades en la fusión (pendiente de verificación)**

En la fusión, a 600 K, las propiedades cambian de forma discontinua:

| Propiedad | Sólido | Fundido | Razón |
|---|---|---|---|
| $\lambda$ [W/(m·K)] | 0.417 | 0.245 | 1.70 |
| $\rho$ [kg/m³] | 1836 | 1650 | 1.11 |
| $C$ [J/(kg·K)] | 1453 | 1296 | 1.12 |

Las discontinuidades son propias del cambio de fase y el modelo las trata mediante la condición de interfaz (Ec. 2.11). La menor conductividad del fundido favorece la acumulación de energía cerca de la superficie una vez iniciada la fusión, y la menor densidad corresponde a una expansión del material. La disminución del calor específico al fundirse no contradice ninguna ecuación, pero no está justificada en el texto; debe contrastarse con la fuente original (Arai, 1979).

**S1.4 · Variación de la densidad del fundido (limitación física)**

Entre 600 y 1439 K la densidad del fundido disminuye de 1650 a 1063 kg/m³, un 36 %. A masa constante, el volumen debe aumentar en la misma proporción: una capa fundida de 1 µm se engrosaría en un factor 1650/1063 ≈ 1.55. El modelo unidimensional, sin embargo, mantiene fijas las coordenadas materiales: utiliza $\rho(T)$ en la ecuación de energía pero no incluye el desplazamiento asociado a la dilatación, de modo que la conservación de la masa no se satisface de forma explícita. Gatsonis et al. (2007) reconocen que desprecian la dilatación térmica y, por esa razón, calculan la recesión con la densidad del material antes de calentarse. S1.4 y S1.5 son, por lo tanto, consecuencias del mismo supuesto.

[Ver simulación del Paso 1](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso1_propiedades.ipynb)

### Densidad de referencia

#### Formulación original

| Símbolo | Valor | Definición según Wu et al. |
|---|---|---|
| $\rho_{ref}$ | 1933 kg/m³ | "reference density of PTFE ($T_c$ = 298 K)" (p. 26) |

La densidad de referencia interviene en la velocidad de recesión de la superficie (Ec. 2.14):

$$v = -\frac{\dot m}{\rho_{ref}}$$

donde $\dot m$ es el flujo másico ablacionado por unidad de área, en kg/(m²·s).

*Función en el modelo.* Convierte el flujo másico en velocidad de retroceso de la superficie (Paso 6, flujo másico y recesión).

#### Evaluación

**Clasificación: Inconsistencia física**

**S1.5 · Discrepancia entre la densidad de referencia y la densidad del sólido (inconsistencia física de alcance limitado)**

*Fundamento físico.* Wu et al. definen $\rho_{ref}$ como la densidad del PTFE a $T_c$ = 298 K, donde el subíndice $c$ corresponde al sólido. La misma Tabla 2.1 proporciona la densidad del sólido como función de la temperatura. Evaluada a 298 K:

| Término | Cálculo | Valor |
|---|---|---|
| constante | 2.119 | 2.119 |
| lineal | 7.92×10⁻⁴ × 298 | +0.236 |
| cuadrático | 2.105×10⁻⁶ × 298² | −0.187 |
| suma × 10³ | | 2168 kg/m³ |

Para un mismo estado, la tabla asigna 2168 kg/m³ en una fila y 1933 kg/m³ en otra. El valor de 1933 kg/m³ tampoco corresponde a ningún otro estado descrito por la tabla:

| Posibilidad examinada | Resultado |
|---|---|
| sólido a 298 K | 2168 kg/m³ |
| fundido a 298 K, extrapolando su correlación | 1861 kg/m³ |
| temperatura a la que el sólido tiene 1933 kg/m³ | aproximadamente 540 K |
| temperatura a la que el fundido tendría 1933 kg/m³ | aproximadamente 196 K, fuera de su dominio |

*Evaluación cuantitativa.* En el capítulo aparecen cinco valores de densidad, cada uno asociado a una ecuación distinta:

| Densidad | Valor | Ecuación | Función |
|---|---|---|---|
| $\rho_c(T)$ | 2168 a 298 K; 1836 a 600 K | Ec. 2.3 | almacenamiento de energía en el sólido |
| $\rho_a(T)$ | 1650 a 600 K | Ecs. 2.7 y 2.15 | almacenamiento de energía en el fundido y flujo másico |
| $\rho_m$ | promedio de sólido y fundido en $T_m$, aproximadamente 1743 | Ecs. 2.11 y 2.12 | avance de la interfaz de fusión |
| $\rho_{ref}$ | 1933 | Ec. 2.14 | conversión del flujo másico en recesión |
| $\rho_c$ constante | 1914 | Ec. 2.27 (validación, p. 29) | caso de prueba con propiedades constantes |

El símbolo $\rho_m$ designa el promedio de sólido y fundido en la Ec. 2.11, pero la densidad del fundido en las Ecs. 2.16 y 2.26; su valor numérico no se reporta. En la sección de resultados (2.3) la densidad no vuelve a mencionarse, de modo que el uso de 1933 kg/m³ en la recesión de la Fig. 2.10 es una inferencia a partir de la Ec. 2.14 y de la Tabla 2.1.

*Implicaciones sobre el modelo.* $\rho_{ref}$ solo interviene en la Ec. 2.14. No afecta la temperatura ni el flujo másico, que la Ec. 2.15 calcula con $\rho_a$; por lo tanto, tampoco la masa ablacionada por pulso. Lo que modifica es la velocidad de recesión, un 12 % mayor con 1933 kg/m³ que con 2168 kg/m³, y con ella la longitud de propelente consumida por pulso. El efecto sobre la posición de la superficie en la simulación es despreciable, porque la recesión, del orden de 0.1 µm, es pequeña frente al espesor de la capa fundida.

El mismo valor de 1933 kg/m³ figura como densidad de referencia en los capítulos 3 y 5, lo que sugiere un valor adoptado deliberadamente y no una errata. Su origen, sin embargo, no se documenta.

[Ver corrección propuesta C1](02_correcciones.md#c1)

### Coeficientes ópticos y de superficie

#### Formulación original

| Símbolo | Valor en la tabla | En SI | Ecuaciones |
|---|---|---|---|
| $\alpha_c$ | 0.056 cm⁻¹ | 5.6 m⁻¹ | absorción en el sólido (Ecs. 2.1 a 2.3) |
| $\alpha_a$ | 0.22 cm⁻¹ | 22 m⁻¹ | absorción en el fundido (Ec. 2.7) |
| $\varepsilon$ | ~0.92 | no aplica | emisión de la superficie (Ecs. 2.4 y 2.10) |
| $R_r$ | no reportado | no aplica | reflexión en la superficie (Ecs. 2.2, 2.4, 2.10 y 2.11) |

*Función en el modelo.* Distribuyen la densidad de flujo del arco entre la fracción reflejada, la absorbida en el volumen y la emitida por la superficie.

#### Evaluación

**Clasificación: Información insuficiente**

**S1.6 · Coeficiente de reflexión no reportado (información insuficiente)**

$R_r$ interviene en cuatro ecuaciones, pero no figura en la Tabla 2.1 ni en el texto del capítulo. Sin este valor, el modelo no puede reproducirse con exactitud.

**S1.7 · Magnitud de la absorción volumétrica (consistencia física)**

La longitud de penetración, $1/\alpha$, es de 18 cm en el sólido y de 4.5 cm en el fundido. En la capa calentada durante un pulso, del orden de 1 µm, la fracción absorbida es aproximadamente $\alpha \cdot 1~\mu\text{m}$:

| Fase | Fracción absorbida en 1 µm |
|---|---|
| sólido | 5.6×10⁻⁶ |
| fundido | 2.2×10⁻⁵ |

Prácticamente toda la energía del arco ingresa, por lo tanto, a través de la superficie. Este resultado es relevante en el Paso 3 (calentamiento sin fusión, Ecs. 2.1 a 2.5), donde la misma energía aparece como flujo superficial y como generación volumétrica.

**S1.8 · Errata en la Tabla 2.1**

La fila correspondiente a $\alpha_a$ indica "Absorption system" en lugar de "Absorption coefficient".

### Entalpías y cinética de despolimerización

#### Formulación original

| Símbolo | Valor | Significado |
|---|---|---|
| $H_m$ | 5.86×10⁴ J/kg | calor latente de fusión |
| $H_p$ | $1.774\times10^{6} - 279.2T$ J/kg | energía de despolimerización por unidad de masa |
| $E_T$ | 3.473 MJ/kg | energía de activación |
| $A_p$ | 3.1×10¹⁹ s⁻¹ | factor de frecuencia |
| $B_p$ | 41 769 K | temperatura de activación |

La temperatura de activación se relaciona con la energía de activación mediante la Ec. 2.9:

$$B_p = \frac{E_T}{R}, \qquad R = 83.14~\text{J/(kg·K)}$$

*Función en el modelo.* $H_m$ interviene en la condición de interfaz (Ecs. 2.11 y 2.12); $H_p$, $A_p$ y $B_p$, en la despolimerización (Ecs. 2.8 y 2.15).

#### Evaluación

**Clasificación: Consistencia**

**S1.9 · Coherencia de los parámetros cinéticos (consistencia matemática)**

$$\frac{E_T}{R} = \frac{3.473\times10^{6}}{83.14} = 41~773~\text{K}$$

El resultado coincide con $B_p$ = 41 769 K dentro de un 0.01 %. La constante $R$ = 83.14 J/(kg·K) está expresada por unidad de masa: corresponde a la constante universal, 8.314 J/(mol·K), dividida por la masa molar del C₂F₄, 0.100 kg/mol.

**S1.10 · Energía de despolimerización (consistencia física)**

$H_p$ es positiva en todo el intervalo del modelo: 1.61×10⁶ J/kg a 600 K y 1.37×10⁶ J/kg a 1439 K.

### Parámetros del circuito

#### Formulación original

| Símbolo | Valor | Significado |
|---|---|---|
| $w$ | 15 mm | ancho de los electrodos |
| $h$ | 45 mm | separación entre electrodos |
| $C$ | 12 µF | capacitancia |
| $V_0$ | 1500 V | tensión de carga |
| $R_{eq}$ | 25.28 mΩ | resistencia equivalente del circuito |
| $L_{eq}$ | 51.33 nH | inductancia equivalente del circuito |

*Función en el modelo.* Determinan la descarga y, a través de ella, la densidad de flujo de calor $I_0(t)$.

#### Evaluación

*Fila de definiciones: estos parámetros se evalúan en el Paso 2 (acoplamiento entre la descarga y la superficie).*

> **Síntesis del paso 1:** las propiedades están completas salvo $R_r$ y los parámetros cinéticos son coherentes entre sí ($B_p = E_T/R$). Las correlaciones del fundido se aplican hasta 1439 K sin intervalo de validez declarado (S1.1), la densidad de referencia no coincide con la densidad del sólido de la misma tabla (S1.5) y el coeficiente de reflexión no se reporta (S1.6).
>
> **Implicación para el paso siguiente:** con los coeficientes de todas las ecuaciones definidos, el paso siguiente examina cómo la descarga del circuito de la Tabla 2.1 se traduce en la densidad de flujo $I_0(t)$ que recibe la superficie.

---

## Paso 2: Acoplamiento entre la descarga y la superficie

**Objetivo:** reconstruir cómo Wu et al. convierten la descarga del circuito en la densidad de flujo de calor $I_0(t)$ que recibe la superficie del PTFE.

**Referencia en el modelo original:** p. 30 (texto posterior a la Ec. 2.29), Tabla 2.1 (parámetros del circuito) y sección 2.3.2 (influencia de la inductancia). $I_0(t)$ interviene en las Ecs. 2.2 a 2.4, 2.7 y 2.10.

### Circuito equivalente

#### Formulación original

Wu et al. indican que "the discharge process of a PPT can be equivalent to that of an RLC circuit" (p. 30), con los parámetros $C$ = 12 µF, $V_0$ = 1500 V, $R_{eq}$ = 25.28 mΩ y $L_{eq}$ = 51.33 nH (Tabla 2.1). No escriben la ecuación del circuito. Para un circuito RLC en serie con el condensador cargado inicialmente a $V_0$, la ecuación es

$$L_{eq}\frac{dI}{dt} + R_{eq} I + \frac{q}{C} = 0, \qquad I = -\frac{dq}{dt}, \qquad q(0) = C V_0,\quad I(0) = 0$$

Con $\alpha = R_{eq}/(2L_{eq})$, $\omega_0 = 1/\sqrt{L_{eq}C}$ y $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$, su solución es

$$I(t) = \frac{V_0}{L_{eq}\omega_d} e^{-\alpha t}\sin(\omega_d t)$$

$$V_C(t) = V_0 e^{-\alpha t}\left[\cos(\omega_d t) + \frac{\alpha}{\omega_d}\sin(\omega_d t)\right]$$

![Anatomía de la descarga: el circuito RLC, el arco y la energía que llega a la superficie](../animaciones/paso2_circuito.svg)

*Función en el modelo.* Proporciona la corriente $I(t)$ y la tensión $V(t)$ con las que se calcula la densidad de flujo de calor.

#### Evaluación

**Clasificación: Información insuficiente**

**S2.1 · Ecuaciones del circuito no documentadas (información insuficiente)**

Wu et al. no escriben la ecuación del circuito, su solución ni las condiciones iniciales. La reconstrucción adopta el RLC en serie estándar. Como esta reconstrucción reproduce la forma de la densidad de flujo de la Fig. 2.8 (siguiente fila), es probable que coincida con la formulación de los autores, aunque no puede confirmarse.

**S2.2 · Régimen de la descarga (consistencia)**

| Magnitud | Valor |
|---|---|
| energía almacenada, $E_0 = \tfrac{1}{2}CV_0^2$ | 13.5 J |
| razón de amortiguamiento, $\zeta = \alpha/\omega_0$ | 0.19 |
| período de oscilación | 5.0 µs |
| corriente máxima | 17.5 kA a 1.1 µs |

Con $\zeta < 1$ la descarga es subamortiguada: la corriente invierte su signo varias veces mientras decae. Esto explica que la densidad de flujo de la Fig. 2.8 presente varios lóbulos y que la descarga se prolongue durante unos 15 µs.

**S2.3 · Resistencia e inductancia constantes (supuesto implícito)**

En un PPT la lámina de plasma se desplaza y la masa ablacionada modifica su resistencia e inductancia. Mantenerlas constantes es la expresión, en el circuito, del acoplamiento unidireccional descrito en S0.11.

### Densidad de flujo de calor sobre la superficie

#### Formulación original

Wu et al. escriben (p. 30): "According to the study results of Alexeev et al. [9], 5% of the input PPT discharge channel energy $E_{tr}$ is taken as the interaction energy between the PPT discharge arc and the propellant surface, and the ablated end surface of the propellant has an area $A_g = hw$. Then,"

$$I_0 = \frac{0.05~V(t)~I(t)}{A_g}$$

| Símbolo | Valor | Significado |
|---|---|---|
| $V(t)$ | no definido | tensión |
| $I(t)$ | solución del circuito | corriente de descarga |
| $A_g = hw$ | 45 mm × 15 mm = 6.75 cm² | área de la cara expuesta |
| 0.05 | Alexeev et al. (2003), ref. [9] | fracción de la energía de la descarga transferida a la superficie |

*Función en el modelo.* Es la densidad de flujo de calor impuesta en las condiciones de frontera de la etapa de calentamiento (Ec. 2.4) y de cambio de fase (Ec. 2.10).

#### Evaluación

**Clasificación: Información insuficiente**

**S2.4 · Tensión no definida (información insuficiente)**

Wu et al. no especifican a qué tensión corresponde $V(t)$. Caben dos interpretaciones: la tensión del condensador, $V_C(t)$, que se obtiene directamente del circuito, o la tensión del arco entre los electrodos, que el modelo no calcula.

**S2.5 · Cambio de signo de $V_C I$ (inconsistencia física)**

El producto $V_C I$ es la potencia que entrega el condensador. Cuando es negativo, la energía regresa al condensador desde la inductancia y no se disipa en el arco. Con los parámetros de la Tabla 2.1, $V_C I$ es negativo durante el 44 % de la descarga. Una densidad de flujo de calor negativa carece de sentido físico en este contexto; si $V(t) = V_C(t)$, la expresión requiere tomar el valor absoluto o anular los intervalos negativos, operación que el texto no menciona.

**S2.6 · Comparación con la Fig. 2.8 (pendiente de verificación)**

Para identificar la interpretación más probable, calculé la densidad de flujo con dos lecturas de la expresión y comparé los máximos de cada lóbulo con la Fig. 2.8:

| Lóbulo | Fig. 2.8 (lectura visual) | $0.05~\lvert V_C I\rvert/A_g$ | $0.05~I^2R_{eq}/A_g$ |
|---|---|---|---|
| 1 | ~1.1×10⁹ W/m², ~0.7 µs | 1.14×10⁹ W/m², 0.61 µs | 0.57×10⁹ W/m², 1.10 µs |
| 2 | ~0.38×10⁹ | 0.41×10⁹ | 0.17×10⁹ |
| 3 | ~0.30×10⁹ | 0.33×10⁹ | 0.05×10⁹ |
| 4 | ~0.10×10⁹ | 0.12×10⁹ | 0.01×10⁹ |
| 5 | ~0.09×10⁹ | 0.10×10⁹ | no aplica |

La lectura $0.05~|V_C I|/A_g$ reproduce el valor y el instante del máximo, así como la secuencia de lóbulos agrupados por pares de altura similar; la lectura $0.05~I^2R_{eq}/A_g$ produce un máximo de la mitad y lóbulos con la mitad de frecuencia. La coincidencia constituye evidencia a favor de que Wu et al. emplearon la tensión del condensador y el valor absoluto, pero no demuestra que ese haya sido su procedimiento, que no está documentado.

**S2.7 · Balance de energía con la lectura $\lvert V_C I\rvert$ (inconsistencia física condicionada a S2.6)**

| Integral sobre la descarga | Valor |
|---|---|
| $\int V_C I~dt$, energía entregada por el condensador | 13.5 J $= E_0$ |
| $\int \lvert V_C I\rvert~dt$ | 24.5 J |
| energía depositada en la cara con $0.05~\lvert V_C I\rvert$ | 1.23 J, el 9.1 % de $E_0$ |
| energía depositada en la cara con $0.05~I^2R_{eq}$ | 0.675 J, el 5 % de $E_0$ |

El valor absoluto contabiliza como energía transferida al arco la que regresa al condensador. Si la interpretación de S2.6 es correcta, la superficie recibe el 9.1 % de la energía almacenada y no el 5 % declarado. La lectura basada en la potencia disipada, $I^2R_{eq}$, conserva exactamente esa fracción.

**S2.8 · Origen de la fracción del 5 % (supuesto explícito)**

La fracción proviene de mediciones de Alexeev et al. (2003) en otro propulsor. Wu et al. la adoptan sin discutir su aplicabilidad a su geometría ni a su circuito.

[Ver simulación del Paso 2](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso2_fuente.ipynb)

[Ver corrección propuesta C2](02_correcciones.md#c2)

### Influencia de la inductancia

#### Formulación original

En la sección 2.3.2, Wu et al. repiten el cálculo con $L_{eq}$ = 4, 24 y 44 nH, manteniendo los demás parámetros, y afirman que "as the circuit inductance decreases, the damping of the discharge circuit increases, the peak heat flux increases, the oscillation decreases, and the energy is released rapidly" (Fig. 2.11).

*Función en el modelo.* Permite analizar cómo la forma de la descarga modifica la ablación (Paso 11, resultados).

#### Evaluación

**Clasificación: Consistencia**

**S2.9 · Tendencias con la inductancia (consistencia física)**

| $L_{eq}$ | $\zeta$ | Período | Máximo de $0.05~\lvert V_C I\rvert/A_g$ |
|---|---|---|---|
| 4 nH | 0.69 | 1.9 µs | 3.1×10⁹ W/m² |
| 24 nH | 0.28 | 3.5 µs | 1.6×10⁹ W/m² |
| 44 nH | 0.21 | 4.7 µs | 1.2×10⁹ W/m² |
| 51.33 nH | 0.19 | 5.0 µs | 1.1×10⁹ W/m² |

Como $\zeta = (R_{eq}/2)\sqrt{C/L_{eq}}$, la reducción de la inductancia aumenta el amortiguamiento y el máximo de la densidad de flujo. El valor de 3.1×10⁹ W/m² para 4 nH concuerda con la Fig. 2.11, de aproximadamente 3×10⁹ W/m². Con $C$ y $V_0$ fijos, la energía almacenada es la misma en todos los casos, como indican los autores.

> **Síntesis del paso 2:** la descarga corresponde a un circuito RLC subamortiguado ($\zeta$ = 0.19, $E_0$ = 13.5 J). La densidad de flujo de la Fig. 2.8 es compatible con la lectura $0.05~|V_C I|/A_g$, que transferiría a la superficie el 9.1 % de la energía almacenada en lugar del 5 % declarado. La conclusión depende de dos datos que el texto no proporciona: las ecuaciones del circuito (S2.1) y la definición de $V(t)$ (S2.4).
>
> **Implicación para el paso siguiente:** con la densidad de flujo $I_0(t)$ reconstruida, el paso siguiente analiza la primera etapa del proceso: el calentamiento del sólido hasta la temperatura de fusión (Ecs. 2.1 a 2.5).

---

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

## Paso 4: Cambio de fase

**Objetivo:** analizar la formulación de la etapa en que coexisten el sólido y el fundido: la continuidad de temperatura en la interfaz, la conducción en el fundido, el sumidero de energía por despolimerización y la condición de frontera en la superficie fundida.

**Referencia en el modelo original:** sección 2.1.2, Ecs. 2.6 a 2.10 (pp. 24 y 25) y Fig. 2.3. Emplea las propiedades del fundido y los parámetros cinéticos (Paso 1) y la densidad de flujo $I_0(t)$ (Paso 2). La posición de la interfaz, que separa los dominios de las Ecs. 2.3 y 2.7, se examina en el Paso 5 (frente de fusión, Ecs. 2.11 a 2.13).

Wu et al. describen esta etapa así: "The solid and molten PTFE coexists at this stage, as shown in Fig. 2.3. For a solid PTFE propellant, Eq. (2.3) remains applicable for describing the internal temperature of the propellant" (p. 24). El sólido conserva entonces la formulación del Paso 3 (calentamiento sin fusión, Ecs. 2.1 a 2.5), con sus dos observaciones (S3.4 y S3.5), y el fundido incorpora dos mecanismos nuevos: la despolimerización en volumen y la salida de energía con la masa ablacionada en la superficie. La representación siguiente reúne los flujos de energía de la etapa con sus órdenes de magnitud:

![Balance de energía de la etapa de cambio de fase](../animaciones/paso4_balance.svg)

Para evaluar la etapa simulé las tres etapas del modelo con un único simulador de entalpía (`simulaciones/ablacion_wu.py`), con las propiedades de la Tabla 2.1, la densidad de flujo $0.05~\lvert V_C I\rvert/A_g$ compatible con la Fig. 2.8 (S2.6), $R_r$ = 0, $T_0$ = 300 K y celdas de 8 nm. El método de entalpía cumple la condición de Stefan sin el término de flujo en la interfaz; el efecto de ese término se examina en el Paso 5.

### Continuidad de temperatura en la interfaz

#### Formulación original

$$T_c(x = s_m) = T_a(x = s_m) T_m \qquad \text{(Ec. 2.6)}$$

donde $T_c$ y $T_a$ son las temperaturas del sólido y del fundido, $s_m$ la posición de la interfaz y $T_m$ = 600 K la temperatura de fusión.

![La Ec. 2.6 impresa y el término convectivo de la Fig. 2.3 no son dimensionalmente homogéneos](../animaciones/paso4_error_dimensiones.svg)

*Función en el modelo.* Acopla las Ecs. 2.3 y 2.7 en la interfaz y fija en ella la temperatura de fusión.

#### Evaluación

**Clasificación: Inconsistencia matemática**

**S4.1 · Signo igual omitido en la Ec. 2.6 (inconsistencia matemática)**

*Demostración.*

*Paso 1.* Tal como está impresa, la Ec. 2.6 iguala una temperatura con el producto de dos temperaturas:

$$[T_c] = \text{K}, \qquad [T_a~T_m] = \text{K}^2$$

*Paso 2.* Una igualdad entre magnitudes de dimensiones distintas no es homogénea; la expresión impresa carece de sentido físico.

*Paso 3.* Con el signo igual restituido, la ecuación expresa la continuidad de temperatura en una interfaz de fusión nítida (S0.5):

$$T_c(s_m) = T_a(s_m) = T_m$$

*Origen de la inconsistencia.* La confirmé en la imagen de la página 25: entre $T_a(x = s_m)$ y $T_m$ no aparece ningún signo. Es un error de composición tipográfica; la lectura del tercer paso de la demostración es la única compatible con la Fig. 2.3, que escribe "$T = T_m$" en la interfaz.

*Implicaciones sobre el modelo.* Ninguna de carácter numérico; afecta solo a quien reproduzca el modelo a partir de la ecuación impresa.

Vacío: tipo A

[Ver corrección C5](02_correcciones.md#c5)

### Conducción en el fundido

#### Formulación original

$$\begin{aligned} \rho_a(T_a) C_a(T_a) \frac{\partial T_a}{\partial t} = {} & \frac{\partial}{\partial x}\left(k_a(T_a) \frac{\partial T_a}{\partial x}\right) + Q_p \\ & + (1-R_r)\alpha_a I_0~e^{-\alpha_a (s-x)} \qquad \text{(Ec. 2.7)} \end{aligned}$$

| Término | Significado físico | Unidades |
|---|---|---|
| $\rho_a C_a~\partial T_a/\partial t$ | tasa de almacenamiento de energía en el fundido | W/m³ |
| $\partial/\partial x~(k_a~\partial T_a/\partial x)$ | divergencia del flujo de calor por conducción | W/m³ |
| $Q_p$ | sumidero de energía por despolimerización (Ec. 2.8) | W/m³ |
| $(1-R_r)\alpha_a I_0~e^{-\alpha_a(s-x)}$ | generación volumétrica por absorción, con $\alpha_a$ = 22 m⁻¹ | W/m³ |

*Función en el modelo.* Determina el campo de temperatura del fundido, $T_a(x,t)$, entre la interfaz y la superficie.

#### Evaluación

**Clasificación: Consistencia, con la misma inconsistencia física del Paso 3**

**S4.2 · Estructura de la ecuación (consistencia matemática)**

Los cuatro términos tienen unidades de W/m³ y la ecuación reproduce la estructura de la Ec. 2.3 con las propiedades del fundido y un término de reacción. La densidad $\rho_a(T_a)$ disminuye de 1650 kg/m³ a 600 K a 1062 kg/m³ a 1440 K; la formulación en malla fija no representa la dilatación asociada (S1.4).

**S4.3 · Absorción volumétrica en el fundido (inconsistencia física, la misma de S3.5)**

La Ec. 2.10 introduce el flujo $(1-R_r) I_0$ completo por la superficie y la Ec. 2.7 vuelve a absorber una fracción de él en volumen, igual que las Ecs. 2.3 y 2.4 en el sólido. Con $\alpha_a$ = 22 m⁻¹, una capa fundida de 2 µm absorbe la fracción $1 - e^{-\alpha_a \cdot 2~\mu\text{m}}$ = 4.4×10⁻⁵ del flujo; el efecto numérico es despreciable, pero el balance de energía no se conserva por la misma razón que en el sólido.

Vacío: tipo A

[Ver corrección C4](02_correcciones.md#c4)

### Despolimerización

#### Formulación original

Wu et al. indican que "Qp is described by the Arrhenius equation [6]" (p. 25):

$$Q_p = -A_p~\rho_a(T_a)~H_p(T_a)~\exp\left(-B_P/T_a\right) \qquad \text{(Ec. 2.8)}$$

$$B_P = E_T/R \qquad \text{(Ec. 2.9)}$$

| Símbolo | Valor (Tabla 2.1) | Qué es |
|---|---|---|
| $A_p$ | 3.1×10¹⁹ s⁻¹ | factor de frecuencia |
| $H_p(T_a)$ | 1.774×10⁶ − 279.2 $T_a$ J/kg | energía de despolimerización por unidad de masa |
| $E_T$ | 3.473 MJ/kg | energía de activación por unidad de masa |
| $R$ | 83.14 J/(kg·K) | "the gas constant" (p. 25) |
| $B_P$ | 41 769 K | temperatura de activación |

*Función en el modelo.* Retira del fundido la energía que consume la ruptura de las cadenas; la misma tasa de reacción determina el flujo másico (Paso 6, ablación y recesión, Ecs. 2.14 y 2.15).

#### Evaluación

**Clasificación: Consistencia**

**S4.4 · Forma de Arrhenius y signo del sumidero (consistencia matemática)**

Verifiqué en la imagen de la página 25 que el exponente es $-B_P/T_a$, la forma de Arrhenius correcta, y que $Q_p$ lleva signo negativo; como $A_p$, $\rho_a$ y $H_p$ son positivos en todo el intervalo de temperatura, $Q_p < 0$ actúa como sumidero en la Ec. 2.7, como corresponde a una reacción endotérmica. Las unidades son s⁻¹ · kg/m³ · J/kg = W/m³.

**S4.5 · Constante de los gases por unidad de masa (consistencia)**

El valor $R$ = 83.14 J/(kg·K) no es la constante universal de los gases, sino la constante específica del monómero $\text{C}_2\text{F}_4$: con una masa molar de 0.100 kg/mol, $R_u/M$ = 8.314/0.100 = 83.1 J/(kg·K). Esta elección es coherente con una energía de activación expresada por unidad de masa, y el cociente $E_T/R$ = 41 773 K coincide con el $B_P$ de la tabla (S1.9). El texto la denomina "the gas constant", lo que puede inducir a usar 8.314 J/(mol·K) con $E_T$ en J/kg; la combinación correcta es la de la tabla.

**S4.6 · Magnitud y localización del sumidero (consistencia física)**

A la temperatura superficial máxima reportada, 1439 K (p. 31), el sumidero alcanza

$$\lvert Q_p \rvert = (3.1\times10^{19})(1062)(1.372\times10^{6})~e^{-41~769/1440} \approx 1.1\times10^{16}~\text{W/m}^3$$

y decae por un factor $e$ con una disminución de temperatura de $T^2/B_P \approx$ 50 K. La reacción queda confinada en una capa de algunos nanómetros junto a la superficie, cuyo espesor y cuya resolución numérica se examinan en el Paso 9 (malla, Ec. 2.22). Integrado sobre el fundido, el sumidero equivale a $\dot m~H_p$, del orden de 2×10⁸ W/m² con el flujo másico máximo de la Fig. 2.8 (lectura visual), es decir, cerca de una quinta parte de la densidad de flujo del arco.

### Condición de frontera en la superficie fundida

#### Formulación original

$$-k_a \left.\frac{\partial T_a}{\partial x}\right|_{x=s} = (1-R_r) I_0 - \sigma\varepsilon T_s^4 - \dot m~C_s~T_s \qquad \text{(Ec. 2.10)}$$

La Fig. 2.3 (p. 24) escribe la misma condición con un último término distinto, $-\dot m~C_s~\partial T_g/\partial x$. Ni $C_s$ ni $T_g$ se definen en el texto.

*Función en el modelo.* Introduce la energía del arco en el fundido y retira la radiación y la energía que se lleva la masa ablacionada.

#### Evaluación

**Clasificación: Inconsistencia matemática; información insuficiente**

**S4.7 · Signo de la condición de frontera (inconsistencia matemática, la misma de S3.4)**

El miembro izquierdo conserva la forma de la Ec. 2.4. Con $x$ medido desde la cola, la superficie es la región más caliente del fundido, $\partial T_a/\partial x > 0$, y el miembro izquierdo es negativo, mientras que el derecho es positivo durante la descarga. La ecuación es correcta en la profundidad $z = s - x$ y en la convención de la Fig. 2.3 el calor que entra es $+k_a~\partial T_a/\partial x$ (C3).

**S4.8 · Término convectivo de la Fig. 2.3 (inconsistencia matemática)**

*Demostración.*

*Paso 1.* Se calculan las unidades del término de la Ec. 2.10:

$$[\dot m~C_s~T_s] = \frac{\text{kg}}{\text{m}^2~\text{s}} \cdot \frac{\text{J}}{\text{kg K}} \cdot \text{K} = \frac{\text{W}}{\text{m}^2}$$

*Paso 2.* Se calculan las unidades del término de la Fig. 2.3:

$$[\dot m~C_s~\partial T_g/\partial x] = \frac{\text{kg}}{\text{m}^2~\text{s}} \cdot \frac{\text{J}}{\text{kg K}} \cdot \frac{\text{K}}{\text{m}} = \frac{\text{W}}{\text{m}^3}$$

*Paso 3.* Los demás términos de la condición, $k_a~\partial T_a/\partial x$, $(1-R_r) I_0$ y $\sigma\varepsilon T_s^4$, tienen unidades de W/m². Solo la forma de la Ec. 2.10 es homogénea.

*Origen de la inconsistencia.* El subíndice $g$ sugiere el gradiente de temperatura del gas en la capa adyacente, propio de un balance de interfaz con el plasma; es una inferencia mía, porque el texto no desarrolla esa capa. El gradiente sin una conductividad no constituye un flujo de calor.

*Implicaciones sobre el modelo.* Adopto la forma de la Ec. 2.10, la única dimensionalmente correcta, y la figura se considera una errata.

**S4.9 · Calor específico y referencia del término convectivo (información insuficiente)**

El símbolo $C_s$ no aparece en la Tabla 2.1 ni en el texto. Por el papel del término, la energía sensible que abandona el fundido con la masa ablacionada, el valor coherente es el calor específico del fundido evaluado en la superficie, $C_a(T_s)$; el subíndice podría indicar también el sólido o el gas. Además, el producto $C_s T_s$ mide la energía sensible desde 0 K, mientras que la ecuación de conducción no fija ninguna referencia absoluta; la energía que efectivamente se retira depende de la temperatura de referencia que se adopte, por ejemplo $T_0$ = 300 K, con la cual el término se reduce en un 21 % a 1440 K.

**S4.10 · Magnitud del término convectivo (pendiente de verificación)**

*Fundamento físico.* La despolimerización retira del fundido la energía química de la reacción ($Q_p$, Ec. 2.8), pero la formulación en malla fija no elimina la masa que reacciona: su energía sensible permanece en el dominio. El término $\dot m~C_s~T_s$ la retira por la superficie. Por lo tanto, no duplica a $Q_p$: ambos términos contabilizan partes distintas de la energía de la masa ablacionada, la química y la sensible.

*Evaluación cuantitativa.* Con $C_s = C_a(T_s)$, $T_s$ absoluta y el flujo másico máximo de la Fig. 2.8 (lectura visual, unos 150 a 185 kg/(m²·s)), el término vale entre 4×10⁸ y 5×10⁸ W/m², del orden de la mitad de la densidad de flujo del arco y el doble del sumidero químico integrado. Simulé la etapa con y sin el término:

| Variante | $T_s$ máxima | Flujo másico máximo | Energía retirada por el término |
|---|---|---|---|
| Wu et al., texto (p. 31) y Fig. 2.8 (lectura visual) | 1439 K a 0.84 µs | unos 185 kg/(m²·s) a 0.86 µs | no reportada |
| sin el término | 1527 K a 0.70 µs | 460 kg/(m²·s) a 0.74 µs | no aplica |
| con $C_s = C_a(T_s)$ y $T_s$ absoluta | 1470 K a 0.67 µs | 156 kg/(m²·s) a 0.72 µs | 17 % de la energía del arco entre 0 y 50 µs |

Sin el término, la temperatura superficial máxima supera en 88 K la reportada y el flujo másico máximo la triplica; con él, ambas magnitudes se aproximan a las de los autores. La coincidencia sugiere que el código de Wu et al. incluye el término con un calor específico cercano a $C_a$ y la temperatura absoluta, pero no lo demuestra. Al reducir las celdas de 8 a 2 nm, la temperatura superficial máxima sube a 1491 K y el flujo másico máximo queda en 154 kg/(m²·s); la temperatura depende todavía de la resolución de la capa de reacción (Paso 9, malla, Ec. 2.22), y ambas magnitudes dependen de $R_r$, que no se reporta (S1.6). El adelanto de unos 0.2 µs de mis instantes es coherente con la diferencia en el tiempo hasta la fusión (S3.9).

*Implicaciones sobre el modelo.* El término no es una corrección menor: controla la temperatura superficial y, a través de la cinética de Arrhenius, el flujo másico. Su definición incompleta impide reproducir el modelo sin una suposición explícita sobre $C_s$ y la referencia de temperatura.

Vacío: tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10)

[Ver corrección C3](02_correcciones.md#c3)

[Ver corrección C5](02_correcciones.md#c5)

[Ver simulación del Paso 4](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso4_cambio_fase.ipynb)

> **Síntesis del paso 4:** la conducción en el fundido (Ec. 2.7) y el sumidero de despolimerización (Ecs. 2.8 y 2.9) son consistentes, con una constante de los gases expresada por unidad de masa del monómero. La continuidad en la interfaz (Ec. 2.6) carece de un signo igual, la condición en la superficie (Ec. 2.10) hereda el signo de la Ec. 2.4 y su último término aparece con dimensiones distintas en la Fig. 2.3, y el calor específico $C_s$ no se define. Este último término retira el 17 % de la energía del arco en mi simulación y es necesario para aproximar la temperatura superficial y el flujo másico reportados, de modo que la indefinición de $C_s$ tiene consecuencias cuantitativas.
>
> **Implicación para el paso siguiente:** con los dominios del sólido y del fundido formulados, el paso siguiente examina cómo se desplaza la interfaz que los separa: la condición de Stefan y la posición del frente de fusión (Ecs. 2.11 a 2.13).

---

## Paso 5: Frente de fusión

**Objetivo:** analizar la condición de balance de energía en la interfaz entre el sólido y el fundido, la velocidad del frente de fusión que resulta de ella y la posición de la interfaz.

**Referencia en el modelo original:** sección 2.1.2, Ecs. 2.11 a 2.13 (pp. 25 y 26) y Fig. 2.3; resultados en la Fig. 2.10 (p. 34). Emplea los campos de temperatura del Paso 4 (cambio de fase, Ecs. 2.6 a 2.10) y la recesión del Paso 6 (ablación y recesión, Ecs. 2.14 y 2.15).

La interfaz se desplaza porque la energía que le llega del fundido supera a la que conduce el sólido; la diferencia se invierte en el calor latente $H_m$. Esa es la física de la condición de Stefan. La formulación de Wu et al. añade un tercer aporte, el flujo del arco evaluado en la interfaz, que modifica de manera decisiva el espesor fundido.

### Condición de Stefan en la interfaz

#### Formulación original

$$\begin{aligned} \rho_m H_m v_m = {} & k_{mc} \left.\frac{dT_c}{dx}\right|_{s_m} - k_{ma} \left.\frac{dT_a}{dx}\right|_{s_m} \\ & + (1-R_r)~I(x,t)\big|_{x=s_m} \qquad \text{(Ec. 2.11)} \end{aligned}$$

$$\begin{aligned} v_m = \frac{1}{\rho_m H_m} \Big[ & k_{mc} \left.\frac{dT_c}{dx}\right|_{x=s_m} - k_{ma} \left.\frac{dT_a}{dx}\right|_{x=s_m} \\ & + (1-R_r)~I(x,t)\big|_{x=s_m} \Big] \qquad \text{(Ec. 2.12)} \end{aligned}$$

| Símbolo | Qué es | Valor |
|---|---|---|
| $H_m$ | calor latente de fusión | 5.86×10⁴ J/kg (Tabla 2.1) |
| $\rho_m$ | "the average density of the solid and molten PTFE at Tm" (p. 25) | no reportado |
| $k_{mc}$, $k_{ma}$ | conductividades del sólido y del fundido en la interfaz | no definidas |
| $v_m$ | "the velocity of the interface motion" (p. 25) | resultado |
| $I(x,t)$ | densidad de flujo del arco en la posición $x$ | Ec. 2.2 para el sólido |

![El término de flujo en la interfaz hace que el material reciba casi el doble de la energía del arco](../animaciones/paso5_error_interfaz.svg)

*Función en el modelo.* Determina la velocidad con que avanza o retrocede el frente de fusión y, con ella, el espesor de la capa fundida.

#### Evaluación

**Clasificación: Inconsistencia física**

**S5.1 · Convención de signos (inconsistencia matemática, la misma de S3.4)**

Con $x$ medido desde la cola, el calor llega a la interfaz desde el fundido con magnitud $+k_{ma}~\partial T_a/\partial x$ y la abandona hacia el sólido con magnitud $+k_{mc}~\partial T_c/\partial x$. La fusión requiere que la primera supere a la segunda, de modo que el balance en esa convención es

$$\rho_m H_m v_m = k_{ma} \frac{\partial T_a}{\partial x} - k_{mc} \frac{\partial T_c}{\partial x}$$

La Ec. 2.11 tiene los signos opuestos, que son los correctos en la profundidad $z = s - x$. Es la misma mezcla de convenciones de las Ecs. 2.1 y 2.4 (C3).

**S5.2 · Parámetros de la interfaz sin valor numérico (información insuficiente)**

Los subíndices de $k_{mc}$ y $k_{ma}$ sugieren las conductividades evaluadas en $T_m$, lo que es una inferencia mía. Con las correlaciones de la Tabla 2.1 resultan $k_c(600)$ = 0.417 W/(m·K) y $k_a(600)$ = 0.245 W/(m·K), y el promedio de las densidades es $\rho_m$ = (1836 + 1650)/2 = 1743 kg/m³. Este último valor no coincide con $\rho_{ref}$ = 1933 kg/m³ ni con ninguna de las densidades de la tabla, por lo que debe calcularse; el texto no lo hace.

**S5.3 · Flujo del arco sumado en la interfaz (inconsistencia física)**

*Fundamento físico.* La condición de Stefan resulta de un balance de energía en un volumen de control de espesor $\varepsilon$ que contiene la interfaz, en el límite $\varepsilon \to 0$. En ese límite solo contribuyen los flujos que son discontinuos en la interfaz. El flujo conductivo lo es, porque la conductividad y el gradiente cambian al pasar de una fase a otra; el flujo del arco que penetra en el material no lo es, porque su atenuación por unidad de longitud es finita ($\alpha_a$ = 22 m⁻¹, $\alpha_c$ = 5.6 m⁻¹).

*Demostración.*

*Paso 1.* La energía del arco que el volumen de control absorbe es la diferencia entre el flujo que entra por su cara del lado del fundido y el que sale por su cara del lado del sólido:

$$\Delta q = I(s_m + \varepsilon/2) - I(s_m - \varepsilon/2)$$

*Paso 2.* Con la Ec. 2.2, la diferencia es proporcional al espesor del volumen de control:

$$\Delta q \approx \alpha~I(s_m)~\varepsilon$$

*Paso 3.* En el límite de una interfaz de espesor nulo la contribución desaparece:

$$\lim_{\varepsilon \to 0} \Delta q = 0$$

*Paso 4.* La Ec. 2.11 suma, en cambio, el flujo completo $(1-R_r)~I(s_m)$, que no es nulo. Ese flujo ya ingresó por la superficie (Ec. 2.10) y su fracción que atraviesa la interfaz se absorbe en el sólido (Ec. 2.3). El término lo contabiliza otra vez.

*Evaluación cuantitativa.* Con $\alpha_a$ = 22 m⁻¹, el flujo que llega a una interfaz situada a 2 µm de la superficie es prácticamente el incidente, $I(s_m) = 0.99996~(1-R_r) I_0$. En el máximo de la densidad de flujo, $I_0 \approx 1.07\times10^{9}$ W/m² (Fig. 2.8, lectura visual), y con $R_r$ = 0, el término por sí solo impone

$$v_m \approx \frac{I_0}{\rho_m H_m} = \frac{1.07\times10^{9}}{(1743)(5.86\times10^{4})} \approx 10~\text{m/s}$$

es decir, un avance de 1 µm en 0.1 µs. En mi simulación de las tres etapas, la interfaz recibe por este término 1722 J/m² entre 0 y 50 µs, el 95 % de los 1817 J/m² que llegan del arco; el material recibe en total el 195 % de la energía incidente. Si además $I(x,t)$ se toma de la Ec. 2.2, que ya incluye el factor $(1-R_r)$, este aparece al cuadrado en la Ec. 2.11.

*Origen de la inconsistencia.* El término corresponde a un medio en que toda la radiación se absorbe en la propia interfaz, que no es el caso del PTFE con los coeficientes de la Tabla 2.1. Es posible que provenga de una formulación con absorción concentrada en el frente; el texto no cita su origen.

*Implicaciones sobre el modelo.* El término viola la conservación de la energía y domina la evolución del frente durante la descarga: con él, la velocidad de la interfaz queda fijada por $I_0$ y no por la conducción.

Vacío: tipo A

[Ver corrección C6](02_correcciones.md#c6)

### Espesor fundido y comparación con la Fig. 2.10

#### Formulación original

Wu et al. reportan que "At approximately 4 μs, as the heat flux decreases, the thickness of the molten PTFE gradually decreases" y que, a 15 µs, "the PTFE propellant at a depth of approximately 1.6 μm is still in the molten state" (p. 33). La Fig. 2.10 (p. 34) muestra la interfaz a unos 2.15 µm de la posición inicial de la superficie hacia 3.7 µs y su retorno a la superficie hacia 42 µs (lectura visual); la Fig. 2.9 mantiene la superficie en 600 K entre unos 35 y 43 µs (lectura visual).

![Espesor fundido máximo de la Fig. 2.10 frente a la cota de conducción y a mis simulaciones](../animaciones/paso5_frente.svg)

*Función en el modelo.* El espesor fundido es el resultado con que los autores sustentan la ablación tardía y la emisión de partículas (p. 33).

#### Evaluación

**Clasificación: Pendiente de verificación**

**S5.4 · El espesor fundido de la Fig. 2.10 excede la conducción permitida por la Tabla 2.1 (pendiente de verificación)**

*Demostración.* Acoto la profundidad que puede alcanzar la isoterma de 600 K a 4 µs con un problema más favorable a la penetración que el de Wu et al.: superficie mantenida desde $t = 0$ a 1440 K, la temperatura máxima reportada; difusividad igual a la máxima de las correlaciones entre 300 y 1440 K; y sin calor latente ni sumidero de despolimerización, que solo pueden frenar el avance.

*Paso 1.* La mayor difusividad de la Tabla 2.1 en ese intervalo corresponde al sólido a 600 K:

$$a_{max} = \frac{k_c(600)}{\rho_c(600)~C_c(600)} = \frac{0.417}{(1836)(1453)} = 1.56\times10^{-7}~\text{m}^2/\text{s}$$

*Paso 2.* Para conducción en un medio semiinfinito con temperatura superficial constante, la isoterma $T_m$ se encuentra donde

$$\operatorname{erfc}\left(\frac{z}{2\sqrt{a_{max} t}}\right) = \frac{T_m - T_0}{T_s - T_0} = \frac{600 - 300}{1440 - 300} = 0.263$$

*Paso 3.* El argumento que satisface la igualdad es 0.791; a $t$ = 4 µs:

$$z_{max} = 2~(0.791)\sqrt{(1.56\times10^{-7})(4\times10^{-6})} = 1.25~\mu\text{m}$$

*Paso 4.* La Fig. 2.10 muestra un espesor de unos 2.15 µm en ese instante (lectura visual), 1.7 veces la cota.

*Evaluación cuantitativa.* Simulé las tres etapas con las Ecs. 2.3 a 2.12 en sus formas con y sin el término de flujo en la interfaz; en ambas incluyo el término convectivo de la Ec. 2.10 con $C_s = C_a(T_s)$ (S4.10):

| Magnitud | Fig. 2.10 y texto | Sin término de flujo | Con el término de la Ec. 2.11 |
|---|---|---|---|
| espesor máximo | 2.15 µm a ~3.7 µs | 0.58 µm a 6.4 µs | 1.59 µm a 3.5 µs |
| espesor a 15 µs | ~1.6 µm | 0 (ya resolidificado) | 1.38 µm |
| fin de la resolidificación | ~42 µs | 12.3 µs | 36.5 µs |
| $T_s$ máxima | 1439 K | 1470 K | 1474 K |

Sin el término de flujo, el espesor máximo es casi cuatro veces menor que el de la Fig. 2.10 y el fundido desaparece a 12 µs, antes del instante en que los autores reportan 1.6 µm de fundido. Con el término, el espesor, el instante del máximo y la duración del fundido adquieren el orden de los reportados. La concordancia es evidencia de que la Fig. 2.10 se obtuvo con la Ec. 2.11 tal como está impresa, pero no lo prueba: el residuo de unos 0.5 µm puede deberse a $R_r$, a la lectura del flujo (S2.6) o a la doble recesión de la Ec. 2.13 (S5.5). Reducir las celdas de 8 a 4 nm modifica el espesor máximo en menos de 0.01 µm, tanto sin el término de flujo (0.59 µm) como con él (1.60 µm), en ambos casos sin el término convectivo.

*Implicaciones sobre el modelo.* Si la interpretación se confirma, el espesor fundido de la Fig. 2.10 y la conclusión que se extrae de él, una capa fundida gruesa que persiste después de la descarga y alimenta la emisión de partículas, están sobreestimados en un factor de 3 a 4.

[Ver simulación del Paso 5](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso5_interfaz.ipynb)

### Posición de la interfaz

#### Formulación original

$$s_m = s - \int v_m~dt \qquad \text{(Ec. 2.13)}$$

donde $s$ es la posición actual de la superficie, que retrocede con la velocidad $v = -\dot m/\rho_{ref}$ (Ec. 2.14), y la recesión acumulada es $\Delta s = \int v~dt$ (p. 26).

![La Ec. 2.13 resta la recesión también a la posición de la interfaz](../animaciones/paso5_error_recesion.svg)

*Función en el modelo.* Ubica la interfaz que separa los dominios de las Ecs. 2.3 y 2.7.

#### Evaluación

**Clasificación: Inconsistencia matemática**

**S5.5 · Recesión contabilizada dos veces (inconsistencia matemática)**

*Demostración.*

*Paso 1.* La velocidad $v_m$ de la Ec. 2.12 resulta de un balance de energía sobre el material, que no se desplaza; es, por lo tanto, la velocidad de la interfaz respecto a un sistema fijo a la barra. Si la fusión comienza en $t_0$ con la superficie en $s_0$, la posición de la interfaz es

$$s_m(t) = s_0 - \int_{t_0}^{t} v_m~dt'$$

*Paso 2.* La superficie retrocede por ablación:

$$s(t) = s_0 - \Delta s(t)$$

*Paso 3.* Sustituyendo $s(t)$ en la Ec. 2.13 se obtiene

$$s_m^{Wu}(t) = s_0 - \Delta s(t) - \int_{t_0}^{t} v_m~dt' = s_m(t) - \Delta s(t)$$

*Paso 4.* La interfaz queda desplazada hacia la cola en la recesión acumulada, y el espesor fundido, $s - s_m$, resulta igual a $\int v_m~dt$ en lugar de $\int v_m~dt - \Delta s$. La recesión se resta dos veces: una a la superficie y otra a la interfaz.

*Evaluación cuantitativa.* En la Fig. 2.10 la recesión final es inferior a 0.1 µm (lectura visual) y en las dos variantes de la tabla de S5.4 vale 0.06 y 0.12 µm, entre el 7 y el 11 % del espesor fundido máximo correspondiente. El efecto es menor que el de S5.3, pero del mismo signo: aumenta el espesor fundido.

*Origen de la inconsistencia.* La expresión sería correcta si $v_m$ fuera la velocidad de la interfaz relativa a la superficie en retroceso, lo que no corresponde a la Ec. 2.12.

*Implicaciones sobre el modelo.* El espesor fundido se sobreestima en la recesión acumulada; la corrección consiste en referir la integral a la posición de la superficie al comenzar la fusión.

Vacío: tipo A

[Ver corrección C7](02_correcciones.md#c7)

> **Síntesis del paso 5:** la condición de Stefan de Wu et al. (Ecs. 2.11 y 2.12) tiene la estructura correcta en la coordenada de profundidad, pero incluye el flujo del arco evaluado en la interfaz, un término que no sobrevive al límite de interfaz delgada y que hace que el material reciba el 195 % de la energía incidente. Sin ese término, la conducción que permiten las propiedades de la Tabla 2.1 no produce más de 0.6 µm de fundido; con él, mi simulación reproduce el orden del espesor, del instante del máximo y de la duración del fundido de la Fig. 2.10. La Ec. 2.13 añade un desplazamiento de la interfaz igual a la recesión acumulada. Ambas inconsistencias aumentan el espesor fundido.
>
> **Implicación para el paso siguiente:** con la interfaz ubicada, el paso siguiente examina la pérdida de masa: el flujo másico integrado sobre el fundido y la velocidad de recesión de la superficie (Ecs. 2.14 y 2.15).

---

## Paso 6: Ablación y recesión

**Objetivo:** analizar cómo el modelo convierte la reacción de despolimerización en pérdida de masa y en desplazamiento de la superficie.

**Referencia en el modelo original:** sección 2.1.2, Ec. 2.14, Ec. 2.15 y expresión de la recesión (p. 26); resultados en las Figs. 2.8 y 2.10 (pp. 33 y 34). Emplea los parámetros cinéticos y la densidad de referencia (Paso 1) y el campo de temperatura del fundido (Paso 4, cambio de fase, Ecs. 2.6 a 2.10).

El flujo másico es la integral, sobre la capa fundida, de la masa que reacciona por unidad de volumen y de tiempo; la recesión es esa masa expresada como espesor de propelente consumido. Las dos expresiones son el punto en que la descripción térmica se convierte en la magnitud que interesa al propulsor, la masa por pulso. La representación siguiente compara la masa y la recesión que se infieren de las figuras de Wu et al. con las de mis simulaciones:

![Masa ablacionada y recesión: lecturas de las Figs. 2.8 y 2.10 frente a mis simulaciones](../animaciones/paso6_masa.svg)

### Flujo másico

#### Formulación original

$$\dot m = A_p \int_{s_m}^{s} \rho_a~\exp\left(-B_p/T_a\right) dx \qquad \text{(Ec. 2.15)}$$

*Función en el modelo.* Determina la masa ablacionada por unidad de área y de tiempo, que interviene en la recesión (Ec. 2.14) y en el término convectivo de la superficie (Ec. 2.10).

#### Evaluación

**Clasificación: Consistencia; supuesto implícito**

**S6.1 · Coherencia con el sumidero de energía (consistencia matemática)**

El integrando tiene unidades de s⁻¹ · kg/m³ y la integral sobre la longitud da kg/(m²·s). La tasa local de reacción, $A_p \rho_a e^{-B_p/T_a}$, es la misma que multiplica a $H_p$ en la Ec. 2.8; por lo tanto, la energía química retirada del fundido es exactamente la que corresponde a la masa ablacionada:

$$\int_{s_m}^{s} Q_p~dx = -\int_{s_m}^{s} H_p(T_a)~A_p \rho_a~e^{-B_p/T_a}~dx$$

**S6.2 · Liberación inmediata de la masa que reacciona (supuesto implícito)**

La Ec. 2.15 cuenta como ablacionada toda la masa que se despolimeriza, en el instante en que se despolimeriza y en cualquier profundidad del fundido. Supone, por lo tanto, que el monómero abandona el material sin demora, el mismo supuesto de S0.8: el transporte del monómero desde su punto de formación hasta la superficie no tiene escala de tiempo propia. Con la cinética de la Tabla 2.1 la reacción se concentra en algunos nanómetros junto a la superficie (S4.6), de modo que el supuesto es menos restrictivo de lo que parece; su validez depende, sin embargo, de una comparación entre el tiempo de reacción y el de transporte que el modelo no contiene.

**S6.3 · Resolución numérica de la capa de reacción (consistencia numérica)**

Comprobé la sensibilidad del flujo másico máximo al tamaño de celda: 460 kg/(m²·s) con celdas de 8 y de 4 nm sin el término convectivo, y 156 y 154 kg/(m²·s) con celdas de 8 y de 2 nm con él. En mi formulación, el máximo del flujo másico está convergido a escala de pocos nanómetros; los requisitos de malla de la formulación de Wu et al. se examinan en el Paso 9 (malla, Ec. 2.22).

Vacío: tipo C (S6.2)

### Velocidad de recesión y masa por pulso

#### Formulación original

$$v = -\frac{\dot m}{\rho_{ref}} \qquad \text{(Ec. 2.14)}$$

donde $\rho_{ref}$ = 1933 kg/m³ es "the reference density of PTFE (Tc = 298 K)" (p. 26), y la recesión acumulada es $\Delta s = \int v~dt$. Wu et al. no reportan la masa ablacionada por pulso; afirman que en el primer ciclo de la densidad de flujo "the ablated mass of the propellant accounts for more than 95% of the total ablated mass" (p. 31).

*Función en el modelo.* Desplaza la superficie expuesta y cuantifica el propelente consumido.

#### Evaluación

**Clasificación: Consistencia, condicionada a C1**

**S6.4 · Signo y significado de la recesión (consistencia)**

Con $x$ medido desde la cola, el signo negativo desplaza la superficie hacia la cola, como corresponde. Dividir por la densidad del sólido frío expresa la recesión como espesor de propelente original consumido, aunque la masa abandone el material desde el fundido, cuya densidad es menor: es una elección coherente con una coordenada referida al material sin deformar, lo que es una inferencia mía. Con esa interpretación, la densidad adecuada es la del sólido a 298 K, $\rho_c(298)$ = 2168 kg/m³, y no 1933 kg/m³ (S1.5 y C1); la diferencia reduce la recesión en un 11 %.

**S6.5 · Coherencia entre las Figs. 2.8 y 2.10 (consistencia)**

*Paso 1.* El pulso de flujo másico de la Fig. 2.8 tiene un máximo de unos 185 kg/(m²·s) y un ancho de unos 0.3 µs (lectura visual), de modo que la masa por unidad de área es aproximadamente

$$\int \dot m~dt \approx (185)(0.3\times10^{-6}) = 5.6\times10^{-5}~\text{kg/m}^2$$

*Paso 2.* Con la Ec. 2.14 y $\rho_{ref}$ = 1933 kg/m³, la recesión correspondiente es

$$\Delta s \approx \frac{5.6\times10^{-5}}{1933} = 0.029~\mu\text{m}$$

*Paso 3.* La superficie de la Fig. 2.10 se estabiliza a unos 0.03 µm por debajo de su posición inicial (lectura visual). Las dos figuras son coherentes entre sí. Sobre el área expuesta de 6.75 cm², la masa por pulso que se infiere de ellas es de unos 37 µg.

**S6.6 · Masa por pulso en mis simulaciones (pendiente de verificación)**

Las simulaciones de esta fila son mi reproducción numérica del modelo de Wu et al. con el simulador de las tres etapas descrito en el Paso 4 (cambio de fase, Ecs. 2.6 a 2.10): propiedades de la Tabla 2.1, densidad de flujo $0.05~\lvert V_C I\rvert/A_g$, $R_r$ = 0, $T_0$ = 300 K y el término convectivo de la Ec. 2.10 con $C_s = C_a(T_s)$. No incorporan ningún dato ajeno al texto. Las dos variantes difieren solo en la condición de Stefan: una usa la Ec. 2.11 corregida (C6) y la otra la Ec. 2.11 tal como está impresa, que es la que mejor reproduce las Figs. 2.9 y 2.10 (S5.4).

| Variante | Masa por unidad de área | Masa por pulso | Recesión con 1933 kg/m³ | Fracción en el primer ciclo |
|---|---|---|---|---|
| Figs. 2.8 y 2.10 (lectura visual) | 5.6×10⁻⁵ kg/m² | ~37 µg | ~0.03 µm | más del 95 % (texto) |
| ecuaciones de Wu con la Ec. 2.11 corregida (C6) | 1.2×10⁻⁴ kg/m² | 80 µg | 0.062 µm | 74 % |
| ecuaciones de Wu tal como están impresas | 2.2×10⁻⁴ kg/m² | 152 µg | 0.116 µm | 58 % |

Mis simulaciones producen entre 2 y 4 veces la masa que se infiere de las figuras, y una fracción menor en el primer ciclo, que termina a 1.41 µs: la masa sigue reaccionando mientras la superficie se enfría después del primer máximo. El pulso de la Fig. 2.8 es más estrecho que el mío, lo que es compatible con un calentamiento menos intenso; un coeficiente de reflexión no nulo (S1.6) o la lectura de la densidad de flujo propuesta en C2 reducirían la masa. Sin $R_r$ la diferencia no puede atribuirse.

*Implicaciones sobre el modelo.* La masa por pulso, la única magnitud del modelo comparable directamente con un propulsor, depende de dos datos que el texto no fija: $R_r$ y la definición de la densidad de flujo. Las formas de las Ecs. 2.14 y 2.15 son correctas.

Vacío: tipo B (S6.4 y S6.6)

[Ver corrección C1](02_correcciones.md#c1)

[Ver simulación del Paso 6](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso6_ablacion.ipynb)

> **Síntesis del paso 6:** el flujo másico (Ec. 2.15) y la velocidad de recesión (Ec. 2.14) son consistentes entre sí, con el sumidero de energía de la Ec. 2.8 y con las Figs. 2.8 y 2.10, cuya masa inferida es de unos 37 µg por pulso. La Ec. 2.15 supone que toda la masa que reacciona se libera en el acto (S6.2), y la recesión usa una densidad de referencia que no es la del sólido frío (C1). Mis simulaciones dan entre 2 y 4 veces esa masa, una diferencia que no puede atribuirse sin $R_r$.
>
> **Implicación para el paso siguiente:** con la pérdida de masa formulada, el paso siguiente examina qué ocurre cuando termina la descarga: el enfriamiento del material y la ablación que los autores atribuyen a esa etapa (Ecs. 2.16 a 2.20).

---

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

## Paso 10: Validación del código

**Objetivo:** evaluar si los dos casos de validación que presentan Wu et al. comprueban las partes del modelo que intervienen en la ablación por arco.

**Referencia en el modelo original:** sección 2.2.2, Ecs. 2.27 a 2.29 y Figs. 2.6 y 2.7 (pp. 29 a 31).

Los autores validan su código con dos soluciones analíticas: la conducción en un sólido semiinfinito sometido a un pulso rectangular de densidad de flujo, y la ablación estacionaria de Kemp. Concluyen que "our program can accurately calculate the ablation characteristics of PTFE" (p. 30). Una validación comprueba lo que ejercita; la representación siguiente compara el régimen de los dos casos con el del pulso del propulsor:

![Régimen de los casos de validación frente al del pulso del propulsor](../animaciones/paso10_regimen.svg)

### Conducción con un pulso rectangular

#### Formulación original

Wu et al. aplican "a rectangular heat source with a power density I0 = 1.0 × 10⁵ W/m² and a pulse width tp = 1 s" con "a density ρc = 1914.0 kg/m³, a specific heat capacity cc = 707.9 J/(kg K), a thermal conductivity kc = 0.2477 W/(m K), and an initial temperature of 300 K" (p. 29), y comparan con la solución analítica

$$\begin{aligned} T(x,t) = {} & T_0 + \frac{2I_0}{k_c}\sqrt{\frac{at}{\pi}}\Bigg[\exp\left(-\frac{x^2}{4at}\right) \qquad \text{(Ec. 2.27)} \\ & - \frac{x}{2}\sqrt{\frac{\pi}{at}}~\text{erfc}\left(\frac{x}{2\sqrt{at}}\right)\Bigg] \\ & - \left[t - t_p\right]\frac{2I_0}{k_c}\sqrt{\frac{a(t-t_p)}{\pi}}\Bigg[\exp\left(-\frac{x^2}{4a(t-t_p)}\right) \\ & - \frac{x}{2}\sqrt{\frac{\pi}{a(t-t_p)}}~\text{erfc}\left(\frac{x}{2\sqrt{a(t-t_p)}}\right)\Bigg] \end{aligned}$$

donde $\left[t - t_p\right]$ vale 1 si $t > t_p$ y 0 en otro caso (p. 30).

*Función en el modelo.* Comprueba la discretización de la conducción en el sólido.

#### Evaluación

**Clasificación: Consistencia; limitación del alcance**

**S10.1 · Solución analítica (consistencia)**

La Ec. 2.27 es la solución clásica para una densidad de flujo constante aplicada sobre un medio semiinfinito, superpuesta con la misma solución desplazada en $t_p$ y con signo opuesto para apagar el pulso. En la superficie y al final del pulso se reduce a

$$\Delta T_s(t_p) = \frac{2I_0}{k_c}\sqrt{\frac{a~t_p}{\pi}} = \frac{2(10^5)}{0.2477}\sqrt{\frac{(1.83\times10^{-7})(1)}{\pi}} = 195~\text{K}$$

con $a = k_c/(\rho_c c_c)$ = 1.83×10⁻⁷ m²/s, lo que coincide con el máximo de unos 495 K de la Fig. 2.6 (lectura visual). El texto llama $\alpha$ a la difusividad y la ecuación la escribe $a$; el corchete $\left[t - t_p\right]$ es una función escalón, no un factor.

**S10.2 · Propiedades distintas de la Tabla 2.1 (información insuficiente)**

Las propiedades constantes de la validación no coinciden con las correlaciones de la Tabla 2.1 a 300 K:

| Propiedad | Validación | Tabla 2.1 a 300 K |
|---|---|---|
| densidad | 1914 kg/m³ | 2168 kg/m³ |
| calor específico | 707.9 J/(kg·K) | 984 J/(kg·K) |
| conductividad | 0.2477 W/(m·K) | 0.234 W/(m·K) |

El texto no indica su origen. La validación comprueba el algoritmo con propiedades constantes, pero no las correlaciones dependientes de la temperatura que emplea el modelo.

**S10.3 · Alcance de la validación térmica (limitación física)**

*Demostración.* Comparo el caso de validación con el pulso del propulsor.

*Paso 1.* La longitud de difusión del caso de validación al final del pulso es

$$\delta = 2\sqrt{a~t_p} = 2\sqrt{(1.83\times10^{-7})(1)} = 0.86~\text{mm}$$

*Paso 2.* En el pulso del propulsor, la capa calentada al comenzar la fusión mide unas 0.3 µm (S3.9) y la capa de reacción unos 3 nm (S9.3): de tres a cinco órdenes de magnitud menos.

*Paso 3.* La temperatura máxima de la validación es de 495 K, inferior a $T_m$ = 600 K.

*Implicaciones sobre el modelo.* El caso no ejercita la fusión, la condición de Stefan, la transformación de coordenadas con fronteras móviles, la despolimerización ni la resolución de escalas nanométricas. Valida la conducción lineal de la etapa 1 en una malla de milímetros, que es la parte del modelo con menos riesgo de error.

Vacío: tipo B

### Ablación estacionaria de Kemp

#### Formulación original

"Under the condition of an external steady-state heat flow, Kemp derived the calculation formulas for the ablated mass flux and the ablated end surface recession velocity" (p. 30):

$$\dot m = \sqrt{\frac{A_p \rho_c k T_s^2}{B_p (h_s - h_{-\infty})}\exp\left(-\frac{B_p}{T_s}\right)} \qquad \text{(Ec. 2.28)}$$

$$v = \sqrt{\frac{A_p k T_s^2}{B_p \rho_s (h_s - h_{-\infty})}\exp\left(-\frac{B_p}{T_s}\right)} \qquad \text{(Ec. 2.29)}$$

donde $h_s - h_{-\infty}$ "is the enthalpy difference before and after ablation of the propellant" (p. 30). La Fig. 2.7 compara estas expresiones con el código entre 700 y 1200 K.

*Función en el modelo.* Comprueba el cálculo del flujo másico y de la recesión.

#### Evaluación

**Clasificación: Consistencia; pendiente de verificación**

**S10.4 · Estructura de las expresiones de Kemp (consistencia)**

*Paso 1.* En ablación estacionaria, la masa reacciona en una capa de espesor $\delta_r = T_s^2/(B_p G)$ junto a la superficie (S9.3), de modo que

$$\dot m \approx A_p \rho~e^{-B_p/T_s}~\delta_r = A_p \rho~e^{-B_p/T_s}\frac{T_s^2~k}{B_p~q}$$

donde $q = k~G$ es la densidad de flujo conducida hacia el interior.

*Paso 2.* En régimen estacionario toda esa densidad de flujo se invierte en llevar la masa ablacionada de su estado inicial al final, $q = \dot m~(h_s - h_{-\infty})$. Sustituyendo:

$$\dot m^2 = \frac{A_p \rho k T_s^2}{B_p (h_s - h_{-\infty})}~e^{-B_p/T_s}$$

*Paso 3.* La raíz cuadrada de la Ec. 2.28 es, por lo tanto, correcta, y la Ec. 2.29 es la Ec. 2.28 dividida por la densidad. La notación cambia de $\rho_c$ a $\rho_s$ entre ambas.

**S10.5 · Diferencia de entalpía no reportada (pendiente de verificación)**

El valor de $h_s - h_{-\infty}$ no se reporta, de modo que la curva analítica de la Fig. 2.7 no puede reproducirse. Despejándolo de cuatro puntos de la figura (lectura visual sobre escala logarítmica) con las propiedades de la validación, obtengo entre 2×10⁴ y 6×10⁴ J/kg, creciente con $T_s$; la energía de despolimerización de la Tabla 2.1 vale 1.5×10⁶ J/kg a 1000 K, a la que se suma el calentamiento desde 300 K. La discrepancia, de uno a dos órdenes de magnitud, excede la incertidumbre de la lectura, pero no puedo atribuirla sin el valor empleado. El cociente entre el flujo másico y la velocidad de recesión de la figura es de unos 2×10³ kg/m³, compatible con la densidad de la validación.

**S10.6 · El régimen estacionario no se alcanza durante el pulso (limitación física)**

*Demostración.*

*Paso 1.* El perfil de temperatura estacionario de una superficie que retrocede con velocidad $v$ se establece en un tiempo del orden de $a/v^2$.

*Paso 2.* Con el flujo másico máximo de la Fig. 2.8 (lectura visual) la velocidad de recesión es

$$v = \frac{185}{1933} = 0.096~\text{m/s}$$

*Paso 3.* Con la difusividad del fundido a 1440 K, 3.4×10⁻⁸ m²/s, y la del sólido a 600 K, 1.56×10⁻⁷ m²/s:

$$\frac{a}{v^2} = 3.7~\mu\text{s} \quad \text{a} \quad 17~\mu\text{s}$$

*Paso 4.* El pulso de flujo másico dura unas 0.3 µs (Fig. 2.8, lectura visual), entre 10 y 60 veces menos.

*Implicaciones sobre el modelo.* La ablación del pulso es transitoria; la validación con Kemp comprueba la cinética y el balance de energía de un régimen que el propulsor no alcanza.

Vacío: tipo B (S10.5)

[Ver simulación del Paso 10](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso10_validacion.ipynb)

> **Síntesis del paso 10:** las soluciones analíticas de la validación (Ecs. 2.27 a 2.29) son correctas y los resultados numéricos coinciden con ellas. Sin embargo, el primer caso se resuelve con propiedades constantes distintas de las de la Tabla 2.1, en un régimen de segundos y milímetros y sin fusión; el segundo describe una ablación estacionaria que el pulso no alcanza y depende de una diferencia de entalpía no reportada. Ninguno de los dos ejercita la condición de Stefan, la transformación de coordenadas ni la resolución de la capa de reacción, que son las partes del modelo en que encontré las inconsistencias de los Pasos 5, 8 y 9.
>
> **Implicación para el paso siguiente:** con la validación examinada, el paso siguiente analiza los resultados del modelo: el proceso básico de ablación y la influencia de la inductancia del circuito (Figs. 2.8 a 2.14).

---

## Paso 11: Resultados

**Objetivo:** contrastar los resultados de Wu et al. con las observaciones de los pasos anteriores y con mi reproducción del modelo, y evaluar las conclusiones sobre la influencia de la inductancia.

**Referencia en el modelo original:** sección 2.3, Figs. 2.8 a 2.14 y Tabla 2.1 (pp. 31 a 37).

Las simulaciones de este paso son mi reproducción del modelo con el simulador de las tres etapas descrito en el Paso 4 (cambio de fase, Ecs. 2.6 a 2.10), con las ecuaciones de Wu et al. tal como están impresas y, para comparar, con la Ec. 2.11 corregida (C6).

![Influencia de la inductancia: Figs. 2.13 y 2.14 frente a mis simulaciones](../animaciones/paso11_inductancia.svg)

### Proceso básico de ablación

#### Formulación original

Con los parámetros de la Tabla 2.1, la superficie alcanza 600 K "after a relaxation time of approximately 0.5 μs", su temperatura máxima es de "1439 K at 0.84 μs", el flujo másico máximo ocurre a 0.86 µs y "the ablated mass of the propellant accounts for more than 95% of the total ablated mass" durante el primer ciclo de la densidad de flujo (p. 31). A 15 µs quedan unas 1.6 µm de fundido (p. 33).

*Función en el modelo.* Es el caso de referencia con que los autores describen el proceso de ablación.

#### Evaluación

**Clasificación: Pendiente de verificación**

**S11.1 · Contraste de los resultados con los pasos anteriores (pendiente de verificación)**

| Resultado | Wu et al. | Mi reproducción | Observación |
|---|---|---|---|
| tiempo hasta 600 K | ~0.5 µs | 0.26 µs con $R_r$ = 0 | requiere $R_r \approx$ 0.6 (S3.9) |
| $T_s$ máxima | 1439 K | 1368 a 1491 K | depende de la malla; 1437 K con celdas de 20 nm (S9.3) |
| flujo másico máximo | ~185 kg/(m²·s) | 156 a 200 kg/(m²·s) | requiere el término convectivo de la Ec. 2.10 (S4.10) |
| espesor fundido máximo | ~2.15 µm | 1.59 µm impreso; 0.58 µm con C6 | término de flujo en la interfaz (S5.3 y S5.4) |
| fundido a 15 µs | ~1.6 µm | 1.38 µm impreso; 0 con C6 | ídem |
| masa por pulso | ~37 µg (inferida) | 80 a 152 µg | depende de $R_r$ y de la densidad de flujo (S6.6) |
| masa en el primer ciclo | más del 95 % | 58 a 74 % | pendiente |

Las lecturas de las Figs. 2.8 a 2.10 son visuales. Con las ecuaciones tal como están impresas, mi reproducción da el orden de magnitud de todos los resultados de los autores; las diferencias se concentran en las magnitudes que dependen de datos no reportados ($R_r$, $C_s$, la malla). Con la Ec. 2.11 corregida, el espesor fundido y su persistencia se reducen por un factor de 3 a 4.

### Influencia de la inductancia

#### Formulación original

"Keeping other calculation parameters unchanged, the equivalent inductance values of the external circuit are set to 4, 24, and 44 nH" (p. 34). Los autores concluyen que al disminuir la inductancia "the damping of the discharge circuit increases, the peak heat flux increases, the oscillation decreases, and the energy is released rapidly" (p. 34), y que con baja inductancia "there is a large amount of ablated propellant, while the thickness of the molten propellant is small" (p. 36).

*Función en el modelo.* Sustenta la recomendación de reducir la inductancia para mejorar la utilización del propelente.

#### Evaluación

**Clasificación: Consistencia física; información insuficiente**

**S11.2 · Inductancia externa o total (información insuficiente)**

El texto llama a los valores "inductance values of the external circuit", pero la Tabla 2.1 da una inductancia equivalente total de 51.33 nH, que no figura entre ellos. Calculé el máximo de la densidad de flujo con las dos lecturas:

| $L$ en el circuito | $\zeta$ | Máximo de $0.05~\lvert V_C I\rvert/A_g$ |
|---|---|---|
| 4 nH (total) | 0.69 | 3.1×10⁹ W/m² |
| 24 nH (total) | 0.28 | 1.6×10⁹ W/m² |
| 44 nH (total) | 0.21 | 1.2×10⁹ W/m² |
| 4 + 7.33 nH | 0.41 | 2.2×10⁹ W/m² |

La Fig. 2.11 muestra máximos de unos 3.0×10⁹, 1.7×10⁹ y 1.35×10⁹ W/m² (lectura visual), compatibles con la primera lectura: los valores son inductancias totales y el caso de referencia de 51.33 nH no forma parte del estudio.

**S11.3 · Tendencias con la inductancia (consistencia física)**

El amortiguamiento relativo $\zeta = (R/2)\sqrt{C/L}$ crece al disminuir $L$, y el máximo de corriente aumenta, como afirman los autores. Simulé los tres casos con las ecuaciones impresas:

| $L$ | Flujo másico máximo, Fig. 2.13 | Mi reproducción | Espesor máximo, Fig. 2.14 | Mi reproducción | Fin del fundido, Fig. 2.14 | Mi reproducción |
|---|---|---|---|---|---|---|
| 4 nH | ~1250 kg/(m²·s) | 585 kg/(m²·s) | ~1.3 µm | 1.06 µm | ~12 µs | 7.5 µs |
| 24 nH | ~460 kg/(m²·s) | 290 kg/(m²·s) | ~1.65 µm | 1.24 µm | ~22 µs | 19.4 µs |
| 44 nH | ~300 kg/(m²·s) | 217 kg/(m²·s) | ~1.85 µm | 1.52 µm | ~29 µs | 31.9 µs |

Las lecturas de las Figs. 2.13 y 2.14 son visuales. Mi reproducción sigue las mismas tendencias: menor inductancia, mayor flujo másico máximo, menor espesor fundido y resolidificación más temprana. El flujo másico máximo de los autores es más sensible a la inductancia que el mío, lo que es compatible con la dependencia de la temperatura superficial respecto de la malla (S9.3).

**S11.4 · Masa total frente a flujo másico máximo (pendiente de verificación)**

Los autores no reportan la masa ablacionada por pulso para ningún caso; la afirmación de que la baja inductancia produce "a large amount of ablated propellant" se apoya en el flujo másico máximo. Integrado en el tiempo, el flujo másico de mi reproducción da 109, 120 y 143 µg para 4, 24 y 44 nH con las ecuaciones impresas, y 86, 71 y 77 µg con la Ec. 2.11 corregida: el pulso es más intenso pero más corto, y la masa total no aumenta al reducir la inductancia. La reducción del espesor fundido sí es robusta: de 1.52 a 1.06 µm con las ecuaciones impresas y de 0.54 a 0.22 µm con C6.

*Implicaciones sobre el modelo.* La recomendación de reducir la inductancia se sostiene por la menor capa fundida, asociada en el texto a la emisión de partículas, que el modelo no representa (S0.10 y S7.5), y no por una mayor masa ablacionada. La masa por pulso, que es la magnitud comparable con el propulsor, debería reportarse.

Vacío: tipo B (S11.2); tipo C (S11.4, emisión de partículas)

[Ver simulación del Paso 11](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso11_resultados.ipynb)

> **Síntesis del paso 11:** con las ecuaciones tal como están impresas, mi reproducción alcanza el orden de magnitud de todos los resultados de Wu et al. y las mismas tendencias con la inductancia, que son inductancias totales y no externas. Las diferencias se concentran en magnitudes que dependen de datos no reportados. El espesor fundido, base de las conclusiones sobre la ablación tardía, se reduce por un factor de 3 a 4 con la condición de Stefan corregida, y la masa total por pulso no aumenta al reducir la inductancia, aunque sí lo haga el flujo másico máximo.
>
> **Implicación para el paso siguiente:** no hay un paso siguiente en el capítulo y la auditoría queda completa. Los vacíos de tipo A se cierran con las correcciones C1 a C10, los de tipo B con el bloque del material y los de tipo C, la liberación de volátiles, la ablación tardía y la emisión de partículas, con el modelo de tiempos característicos (`04_acople.md`).

---

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039. Referencia [9] de Wu et al.; no consultado.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227, 43rd AIAA/ASME/SAE/ASEE Joint Propulsion Conference.
- Clark, B. L. (1971). An experimental and analytical investigation of Teflon ablation heat transfer parameters by the method of nonlinear estimation. Cornell University. Citado a través de Gatsonis et al. (2007).
- Kemp, N. H. (1968). Surface recession velocity of an ablating polymer. AIAA Journal, 6(9), 1790 a 1791. Referencia [8] de Wu et al.; no consultado.
- Arai, N. (1979). Transient ablation of Teflon in intense radiative and convective environments. AIAA Journal, 17(6), 634 a 640. Referencia [10] de Wu et al., impresa como "Aral N."; no consultado.
- Arai, N. (1979). An analytical investigation of the transient ablation of Teflon in convective and radiative environments. Institute of Space and Aeronautical Science, University of Tokyo. Referencia [11] de Wu et al.; no consultado.

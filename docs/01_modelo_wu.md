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

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039. Referencia [9] de Wu et al.; no consultado.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227, 43rd AIAA/ASME/SAE/ASEE Joint Propulsion Conference.
- Clark, B. L. (1971). An experimental and analytical investigation of Teflon ablation heat transfer parameters by the method of nonlinear estimation. Cornell University. Citado a través de Gatsonis et al. (2007).
- Arai, N. (1979). Transient ablation of Teflon in intense radiative and convective environments. AIAA Journal, 17(6), 634 a 640. Referencia [10] de Wu et al., impresa como "Aral N."; no consultado.
- Arai, N. (1979). An analytical investigation of the transient ablation of Teflon in convective and radiative environments. Institute of Space and Aeronautical Science, University of Tokyo. Referencia [11] de Wu et al.; no consultado.

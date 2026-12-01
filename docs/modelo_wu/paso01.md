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


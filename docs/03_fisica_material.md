# Física del material: el PTFE como sistema físico

Este documento reúne el bloque invariante del material: las propiedades del PTFE y los tiempos característicos que se derivan de su estructura y que no dependen del mecanismo del propulsor. La fuente de calor, sea el arco de este trabajo o un láser en trabajo futuro, solo decide qué región del mapa de regímenes de la sección 6 recorre el proceso. Recorro el material de la escala molecular a la macroscópica: primero los enlaces y su ruptura, después la conformación de la cadena y su empaquetamiento, luego las propiedades térmicas y mecánicas que resultan, y por último los relojes que compiten durante el pulso y el número adimensional que decide si la masa que reacciona abandona el material.

Cada sección tiene dos columnas: a la izquierda, el mecanismo y las ecuaciones que lo gobiernan; a la derecha, los valores con su origen y su estado epistémico, y su interpretación. Uso cuatro estados: *medido*, cuando el valor proviene de una medición experimental publicada; *calculado*, cuando lo obtengo con una relación física a partir de valores medidos o tabulados; *inferido*, cuando depende de un supuesto, de una analogía o de un ajuste sin medición trazable; y *pendiente*, cuando no tengo el dato o no he verificado su fuente. Las funciones de la Tabla 2.1 de Wu et al. (2025) las clasifico como inferidas, porque son un ajuste de datos internos no publicados de un solo grupo (sección 3). Las cuentas aparecen solo cuando el valor es mío. Los números de la auditoría se citan con su observación SN.k de `01_modelo_wu.md`, y cada sección termina indicando qué vacío de tipo B o C de `04_acople.md` cierra.

## 1. Estabilidad molecular

El PTFE, $[\text{CF}_2\text{–CF}_2]_n$, es un fluoropolímero semicristalino con un esqueleto de carbonos saturados de hibridación sp³ rodeado por átomos de flúor. Solo tiene dos tipos de enlace covalente, C–C y C–F, de modo que la pregunta molecular es cuál de los dos se rompe primero y qué ocurre después. La ruptura C–C corta el esqueleto y forma dos extremos radicalarios; la ruptura C–F libera un átomo de flúor y deja la cadena principal intacta; un extremo radicalario se despropaga liberando monómero, tetrafluoroetileno, en una secuencia ordenada de escisiones β.

### Homólisis y entalpías de disociación

#### Ecuaciones

Las dos homólisis posibles y la despropagación son:

$$\text{R–CF}_2\text{–CF}_2\text{–R}' \rightarrow \text{R–CF}_2^{\bullet} + {}^{\bullet}\text{CF}_2\text{–R}' \qquad \text{(escisión C–C)}$$

$$\text{R–CF}_2\text{–CF}_2\text{–R}' \rightarrow \text{R–C}^{\bullet}\text{F–CF}_2\text{–R}' + \text{F}^{\bullet} \qquad \text{(escisión C–F)}$$

$$P_n^{\bullet} \rightarrow P_{n-1}^{\bullet} + \text{C}_2\text{F}_4$$

Para cuantificar la estabilidad de cada enlace uso el perfluoroetano, C₂F₆, como compuesto modelo de un segmento interno de la cadena: conserva los enlaces C–C y C–F y los carbonos saturados y fluorados, y tiene datos termoquímicos en fase gaseosa. La entalpía de disociación es la entalpía de la reacción de homólisis, que la ley de Hess obtiene de las entalpías de formación:

$$\Delta_r H^\circ = \sum_i \nu_i~\Delta_f H^\circ_i$$

| Término | Expresión | Qué es |
|---|---|---|
| $D^\circ_{CC}$ | $2~\Delta_f H^\circ(\text{CF}_3^{\bullet}) - \Delta_f H^\circ(\text{C}_2\text{F}_6)$ | entalpía de $\text{CF}_3\text{–CF}_3 \rightarrow 2~\text{CF}_3^{\bullet}$ |
| $D^\circ_{CF}$ | $\Delta_f H^\circ(\text{C}_2\text{F}_5^{\bullet}) + \Delta_f H^\circ(\text{F}^{\bullet}) - \Delta_f H^\circ(\text{C}_2\text{F}_6)$ | entalpía de $\text{C}_2\text{F}_6 \rightarrow \text{C}_2\text{F}_5^{\bullet} + \text{F}^{\bullet}$ |
| $u^2(D^\circ_{CC})$ | $4~u^2(\text{CF}_3^{\bullet}) + u^2(\text{C}_2\text{F}_6)$ | propagación de incertidumbres independientes |
| $u^2(D^\circ_{CF})$ | $u^2(\text{C}_2\text{F}_5^{\bullet}) + u^2(\text{F}^{\bullet}) + u^2(\text{C}_2\text{F}_6)$ | ídem |

*Paso 1.* Con las entalpías de formación de la tabla de la derecha, la disociación C–C es

$$D^\circ_{CC} = 2(-467.4) - (-1344.0) = 409.2 \pm 17.3~\text{kJ/mol}$$

*Paso 2.* La disociación C–F es

$$D^\circ_{CF} = -892.9 + 79.38 - (-1344.0) = 530.5 \pm 5.7~\text{kJ/mol}$$

*Paso 3.* En la diferencia, el término del C₂F₆ se cancela, de modo que su incertidumbre no se propaga:

$$\Delta D^\circ = D^\circ_{CF} - D^\circ_{CC} = 121.3 \pm 17.3~\text{kJ/mol}$$

#### Valores, estado e interpretación

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| $\Delta_f H^\circ(\text{CF}_3^{\bullet})$, gas, 298.15 K | −467.4 ± 8.4 kJ/mol | Giannetti (2005) | medido (verificación primaria pendiente) |
| $\Delta_f H^\circ(\text{C}_2\text{F}_5^{\bullet})$ | −892.9 ± 4.0 kJ/mol | Giannetti (2005) | medido (verificación primaria pendiente) |
| $\Delta_f H^\circ(\text{C}_2\text{F}_6)$ | −1344.0 ± 4.0 kJ/mol | Giannetti (2005) | medido (verificación primaria pendiente) |
| $\Delta_f H^\circ(\text{F}^{\bullet})$ | +79.38 ± 0.30 kJ/mol | Giannetti (2005) | medido (verificación primaria pendiente) |
| $D^\circ_{CC}$ en C₂F₆ | 409.2 ± 17.3 kJ/mol | ley de Hess, Paso 1 | calculado |
| $D^\circ_{CF}$ en C₂F₆ | 530.5 ± 5.7 kJ/mol | ley de Hess, Paso 2 | calculado |
| $\Delta D^\circ$ | 121.3 ± 17.3 kJ/mol (29.6 % de $D^\circ_{CC}$) | Paso 3 | calculado |
| Energía del enlace C–F, valor genérico | 466 a 485 kJ/mol (hasta 552) | marco teórico, Yu et al. (2025) | pendiente |
| Escisión C–C en la degradación de polímeros | 313 a 400 kJ/mol | marco teórico, Giannetti (2005) | pendiente |
| $D^\circ_{CC}$ por ciclo termoquímico de polimerización | 371.8 kJ/mol | cálculo previo no auditado | pendiente |

Los valores de 466 a 485 kJ/mol del marco teórico y el de 530.5 kJ/mol no se contradicen, porque no son la misma magnitud. El primero es una energía de enlace C–F típica; el segundo es la entalpía de romper el primer enlace C–F de una molécula concreta, en fase gaseosa y a 298 K.

La discrepancia de 37.4 kJ/mol entre el compuesto modelo y el ciclo de polimerización indica que el entorno molecular elegido pesa del orden del 10 %. Ninguno de los dos valores describe la fase condensada a la temperatura de la ablación; el compuesto modelo solo fija una referencia de la jerarquía C–C frente a C–F: el enlace C–F cuesta un 30 % más.

### De la entalpía de enlace a los parámetros de Wu

#### Ecuaciones

Wu et al. describen la despolimerización con una tasa de Arrhenius de un solo parámetro de activación y una entalpía de reacción dependiente de la temperatura:

| Término | Expresión | Qué es |
|---|---|---|
| $k(T)$ | $A_p~e^{-B_p/T}$ | constante de velocidad de la despolimerización, s⁻¹ |
| $Q_p$ | $-H_p(T)~A_p~\rho~e^{-B_p/T}$ | sumidero volumétrico de energía (Ec. 2.8), W/m³ |
| $E_a$ | $R~B_p = E_T~M_{C_2F_4}$ | energía de activación molar |
| $H_p(T)~M_{C_2F_4}$ | | entalpía de despolimerización por mol de monómero |

La comparación de las tres energías es informativa. La entalpía de despolimerización por mol de monómero, 169 kJ/mol, es mucho menor que $D^\circ_{CC}$, como corresponde a un balance neto: cada paso de la despropagación rompe un enlace σ C–C de la cadena, pero forma el enlace π del C₂F₄ liberado. La diferencia, 240 kJ/mol, sería entonces la energía de ese enlace π; es una inferencia mía que todavía no he contrastado con un valor independiente.

La energía de activación, 347 kJ/mol, queda entre ambas y por debajo de $D^\circ_{CC}$. En general $D^\circ \neq E_a$: la entalpía de disociación es una diferencia entre estados, mientras que la energía de activación de una reacción en cadena radicalaria es una combinación de las de iniciación, propagación y terminación. Que $E_a$ caiga cerca del intervalo de escisión C–C de la literatura y lejos del C–F sugiere que $B_p$ corresponde de hecho a la ruptura del esqueleto, coherente con el mecanismo de escisión aleatoria seguida de despropagación. Es una coincidencia numérica, no una demostración.

#### Valores, estado e interpretación

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| $A_p$ | 3.1×10¹⁹ s⁻¹ | Wu et al. (2025), Tabla 2.1 | inferido (ajuste a datos de ablación) |
| $B_p$ | 41 769 K | Wu et al. (2025), Tabla 2.1 | inferido |
| $E_T$ | 3.473×10⁶ J/kg | Wu et al. (2025), Tabla 2.1 | inferido |
| $E_a$ | 347.3 kJ/mol | $R B_p$ y $E_T M$, idénticos (S1.9) | calculado |
| $H_p(T)$ | $1.774\times10^6 - 279.2~T$ J/kg | Wu et al. (2025), Tabla 2.1 | inferido |
| $H_p(298)~M_{C_2F_4}$ | 169.1 kJ/mol | | calculado |
| $D^\circ_{CC} - H_p(298)~M_{C_2F_4}$ | 240 kJ/mol | diferencia de las dos filas anteriores | inferido |
| Cinética de Siegle et al. (1964) y Madorsky et al. (1953) | $A$ = 4.7×10¹⁸ s⁻¹, $B$ = 40 511 K | borrador anterior, sin verificar | pendiente |

La fila de Siegle y Madorsky del borrador anterior era incoherente consigo misma: con $B$ = 40 511 K, $R B$ = 336.8 kJ/mol y no 347.3 kJ/mol. La retiro de las cuentas y uso en todo el documento los parámetros de Wu, que son los que la auditoría verificó.

La lección física de esta sección es que romper un enlace no equivale a perder masa. La escisión modifica la conectividad, la despropagación fragmenta la cadena y solo la liberación del fragmento hacia el entorno transfiere masa. El modelo de Wu identifica las tres etapas, porque cuenta como ablacionada toda la masa que reacciona (S6.2); la sección 4 las separa.

[Ver simulación del bloque del material](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/fisica_material.ipynb)

> **Síntesis de la sección 1:** El enlace C–C, con 409.2 kJ/mol en el compuesto modelo, es un 30 % más débil que el C–F; la energía de activación de Wu, 347.3 kJ/mol, es compatible con la escisión del esqueleto, y la entalpía de despolimerización es un balance neto entre un enlace σ roto y un enlace π formado.
>
> **Vacío que cierra:** Ninguno de la tabla de `04_acople.md` directamente. Ancla $B_p$ y $H_p$ a una referencia molecular (S1.9 y S1.10, consistentes) y prepara la distinción entre generación y liberación de volátiles de la sección 4.

## 2. Conformación, estructura cristalina y densidad

La estabilidad de los enlaces no determina por sí sola cómo se ordena la cadena ni cuánto volumen ocupa. Esa información está en la energía de la conformación molecular y en el empaquetamiento de las cadenas, que fijan la densidad del cristal; el material real es una mezcla de cristal, fase amorfa y poros.

### Conformación y geometría helicoidal

#### Ecuaciones

La energía de la conformación se descompone en contribuciones de estiramiento de enlaces, deformación angular, torsión e interacciones no enlazadas:

$$U_{mol} = U_{enl} + U_{ang} + U_{tors} + U_{no~enl}$$

La conformación de equilibrio es un mínimo estable de esa energía respecto a la desviación torsional $\delta\varphi$:

$$\frac{\partial U}{\partial \varphi} = 0, \qquad \frac{\partial^2 U}{\partial \varphi^2} > 0$$

En el polietileno el mínimo es el zigzag plano. En el PTFE, el radio de van der Waals del flúor, 1.47 Å frente a 1.20 Å del hidrógeno (Bondi, 1964), hace que los átomos de flúor de carbonos alternos se repelan en el zigzag plano, y la cadena se tuerce hasta una hélice. No tengo parametrizado el perfil $U(\varphi)$ del PTFE, de modo que este argumento es cualitativo.

Clark (1999) describe la hélice, a partir de difracción de rayos X y de electrones, con el número de unidades CF₂ por repetición $u$, el número de vueltas por repetición $t$ y el avance axial por unidad CF₂ $s$:

| Término | Expresión | Qué es |
|---|---|---|
| $r$ | $u/t = P/s$ | unidades CF₂ por vuelta |
| $P$ | $r~s$ | avance axial por vuelta |
| $\Theta$ | $360^\circ/r$ | giro entre unidades CF₂ consecutivas |
| $c$ | $u~s = t~P$ | período axial de la repetición |

#### Valores, estado e interpretación

| Magnitud | Forma II (por debajo de 19 °C) | Forma IV (19 a 30 °C) | Origen | Estado |
|---|---|---|---|---|
| $s$ | 1.300 Å | 1.300 Å | Clark (1999) | medido |
| $r$ | 2.159 (antes 13/6, no conmensurable) | 15/7 = 2.1429 | Clark (1999) | medido |
| $P$ | 2.807 Å | 2.786 Å | $P = rs$ | calculado |
| $\Theta$ | 166.74° | 168.00° | $\Theta = 360^\circ/r$ | calculado |
| $c$ | no establecido | 19.5 Å | $c = us$ | calculado |

La transición II → IV, de primer orden, destuerce la hélice: $\Theta$ sube 1.3°, y ambas formas quedan a 12° o 13° del zigzag plano. El material tiene, por lo tanto, movilidad conformacional a temperatura ambiente, muy por debajo de la fusión a 600 K.

Rae y Brown (2005) midieron que el módulo de Young sigue esas transiciones: unos 3 GPa en la forma II (−50 °C), un máximo local en la transición, unos 1 GPa en la forma IV (25 °C) y una caída hasta unos 0.1 GPa en la forma I (150 °C). La rigidez macroscópica depende de la conformación; no es un valor fijo.

### Densidad del cristal y del material real

#### Ecuaciones

La geometría helicoidal da la distribución axial de las unidades CF₂, pero no el volumen que ocupan. Para obtenerlo considero el empaquetamiento hexagonal de la forma IV, con una cadena por celda, separación $a_0$ entre ejes y ángulo $\gamma$ = 120° entre vectores de red:

| Término | Expresión | Qué es |
|---|---|---|
| $A_s$ | $a_0^2 \sin\gamma = (\sqrt{3}/2)~a_0^2$ | área transversal por cadena |
| $V_s$ | $A_s~s$ | volumen asociado a una unidad CF₂ (no es una celda completa) |
| $m_u$ | $M_u/N_A$ | masa de una unidad CF₂ |
| $\rho_c$ | $M_u/(N_A~A_s~s)$ | densidad cristalográfica |

*Paso 1.* Con $a_0$ = 5.66 Å, el área por cadena y el volumen por unidad son

$$A_s = \frac{\sqrt{3}}{2}(5.66)^2 = 27.74~\text{Å}^2, \qquad V_s = (27.74)(1.300) = 36.07~\text{Å}^3$$

*Paso 2.* Con $M_u$ = 50.008×10⁻³ kg/mol, la densidad del cristal de la forma IV es

$$\rho_c = \frac{50.008\times10^{-3}}{(6.02214\times10^{23})(3.607\times10^{-29})} = 2302~\text{kg/m}^3$$

El material real es menos denso que el cristal ideal. La cristalinidad en masa de un material sin poros se obtiene de la regla de mezclas de los volúmenes específicos:

$$X_c = \frac{\rho_c~(\rho - \rho_{am})}{\rho~(\rho_c - \rho_{am})}$$

La ecuación muestra el problema: $X_c$ depende de la densidad de la fase amorfa, que no tengo con fuente. Con $\rho$ = 2168.9 kg/m³ y valores ilustrativos de $\rho_{am}$, la cristalinidad cambia mucho:

| $\rho_{am}$ [kg/m³] | $X_c$ con $\rho_c$ = 2302 | $X_c$ con $\rho_c$ = 2344 |
|---|---|---|
| 1950 | 0.66 | 0.60 |
| 2000 | 0.59 | 0.53 |
| 2050 | 0.50 | 0.44 |

#### Valores, estado e interpretación

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| $a_0$, forma IV | 5.66 Å | Clark (1999) | medido |
| $\rho_c$, forma IV, 25 °C | 2302 kg/m³ | Paso 2; coincide con Clark (1999) | calculado |
| $\rho_c$, forma II, 0 °C | 2344 kg/m³ | Clark (1999) | medido |
| PTFE sinterizado, 21 ± 1 °C | 2168.9 ± 0.1 kg/m³ | Rae y Brown (2016), picnometría de helio | medido |
| $\rho_c(298)$ de la Tabla 2.1 | 2168 kg/m³ | Wu et al. (2025); S1.5 | calculado |
| $\rho_{ref}$ de la Tabla 2.1 | 1933 kg/m³ | Wu et al. (2025), sin fuente | pendiente |
| Déficit del sinterizado frente al cristal IV | 5.78 % | $(2302 - 2168.9)/2302$ | calculado |
| Cristalinidad $X_c$ | sin valor | requiere $\rho_{am}$ y porosidad | pendiente |

El déficit de 5.78 % agrupa dos causas, la fase amorfa y la porosidad, y no equivale directamente a la fracción amorfa. El intervalo de 0.59 a 0.63 que figuraba en el borrador anterior no se reproduce sin declarar $\rho_{am}$, y no tengo el cálculo que lo originó; lo dejo como pendiente.

La densidad medida resuelve la pregunta de S1.5. La recesión convierte masa ablacionada en longitud de barra consumida, y esa longitud se mide sobre el material inicial; la densidad que le corresponde es la del PTFE real a la temperatura inicial. La medición de Rae y Brown, 2168.9 kg/m³, coincide con $\rho_c(298)$ de la Tabla 2.1 dentro del 0.1 %, mientras que 1933 kg/m³ no corresponde ni al cristal, ni al material real, ni a ningún estado de la tabla. La corrección C1 queda así anclada a una medición independiente y no solo a la coherencia interna de la tabla.

[Ver simulación del bloque del material](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/fisica_material.ipynb)

> **Síntesis de la sección 2:** La repulsión entre átomos de flúor tuerce la cadena en una hélice 15/7; su empaquetamiento hexagonal da un cristal de 2302 kg/m³, y el material real, medido en 2168.9 kg/m³, es un 5.78 % menos denso por la fase amorfa y los poros.
>
> **Vacío que cierra:** "Densidad de referencia sin fuente", Paso 1 (S1.5), tipo B. La densidad del material inicial está medida y respalda C1. La cristalinidad queda pendiente.

## 3. Propiedades térmicas y mecánicas, y su rango de validez

Las propiedades térmicas provienen de las funciones de la Tabla 2.1, examinadas en el Paso 1 (propiedades del PTFE, Tabla 2.1). Su genealogía, documentada en mi marco teórico, explica su estado epistémico: Zhang et al. (2017) reportaron valores constantes, medidos en muestras de fabricación propia y calificados por ellos mismos como una estimación aproximada; las funciones polinómicas aparecen por primera vez, sin cita, en Ou et al. (2018), y la salvedad desaparece en los trabajos posteriores del grupo, incluido Wu et al. (2025). Las funciones no provienen de una medición trazable; las clasifico como inferidas.

### Difusividad térmica y rango de validez

#### Ecuaciones

La propiedad que gobierna la penetración de una perturbación de temperatura es la difusividad térmica, que combina conductividad, densidad y calor específico:

$$a = \frac{\lambda}{\rho~C}$$

La validación cruzada de las funciones solo es posible a temperatura ambiente: $\rho_c(298)$ coincide con la medición de Rae y Brown dentro del 0.1 %, y $\lambda_c(298)$ y $C_c(298)$ caen dentro del 7 % y del 2 % de valores de consenso para el PTFE. En el fundido no existe ninguna verificación independiente.

La difusividad del fundido no es una constante. Entre 600 y 1203 K cae un factor 7 por la forma cuadrática de $\lambda_a$, y no sé si ese mínimo es físico o un efecto del ajuste (S1.1). En lugar de fijar un valor, declaro el intervalo que la Tabla 2.1 recorre en el dominio del pulso:

$$1.6\times10^{-8} \le a_a \le 1.14\times10^{-7}~\text{m}^2/\text{s} \qquad (600 \le T \le 1440~\text{K})$$

Ese intervalo se propaga de forma distinta a cada resultado. La longitud de difusión térmica escala con $\sqrt{a}$ y cambia un factor 2.7; el tiempo de relajación $\tau_0$ escala con $a$ (sección 4); y el umbral del coeficiente de difusión del monómero escala con $a$ y cambia un factor 7 (sección 5).

#### Valores, estado e interpretación

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| $\lambda_c(298)$ | 0.232 W/(m·K) | Tabla 2.1; 7 % de valores de consenso | inferido |
| $C_c(298)$ | 981 J/(kg·K) | Tabla 2.1; 2 % de valores de consenso | inferido |
| $a_c(298)$ | 1.093×10⁻⁷ m²/s | $\lambda_c/(\rho_c C_c)$ | calculado |
| $a_a(600)$ | 1.14×10⁻⁷ m²/s | Tabla 2.1 | calculado |
| $a_a(1203)$, mínimo | 1.6×10⁻⁸ m²/s | Tabla 2.1; mínimo de $\lambda_a$ (S1.1) | calculado |
| $a_a(1440)$ | 3.4×10⁻⁸ m²/s | Tabla 2.1 | calculado |
| $\lambda_c(T_m)/\lambda_a(T_m)$ | 1.70 | Tabla 2.1 (S1.3) | calculado |
| Ídem, propelente del cap. 3 de Wu | 0.36/0.24 = 1.5 | Wu et al. (2025), Tabla 3.1 | inferido |
| Calor latente de fusión $H_m$ | 5.86×10⁴ J/kg | Wu et al. (2025), Tabla 2.1 | inferido |
| Difusividad del fundido del borrador anterior | 1.06×10⁻⁷ m²/s | sin fuente | pendiente (retirada) |

La difusividad que retiré del borrador anterior quedaba en el extremo alto del intervalo sin justificación. La sustituyo por $a_a(T)$ de la Tabla 2.1 evaluada a la temperatura de cada cálculo, con el intervalo declarado como incertidumbre.

### Respuesta mecánica y acústica

#### Ecuaciones

La respuesta mecánica entra en dos relojes: el acústico, que decide si los esfuerzos quedan confinados, y el viscoso, que decide si el fundido fluye o responde como un sólido. Las velocidades del sonido y los módulos elásticos están relacionados por

$$G = \rho~C_T^2, \qquad M = K + \tfrac{4}{3}G = \rho~C_L^2$$

y el tiempo de relajación viscosa del modelo de Maxwell es $\tau_{visc} = \eta/G$.

El módulo dinámico triplica el cuasiestático por la naturaleza viscoelástica del PTFE; en la escala del pulso corresponde el dinámico. Del fundido no hay velocidad del sonido medida, y esa ausencia es la que vuelve estimado el $\tau_0$ del fundido (sección 4).

#### Valores, estado e interpretación

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| Velocidad longitudinal $C_L$ | 1312 ± 5 m/s | Rae y Brown (2016) | medido |
| Velocidad de corte $C_T$ | 518 ± 1 m/s | Rae y Brown (2016) | medido |
| Módulo de corte dinámico $G$ | 0.582 ± 0.002 GPa | Rae y Brown (2016) | medido |
| Módulo de Young dinámico $E$ | 1.638 ± 0.007 GPa | Rae y Brown (2016) | medido |
| Módulo volumétrico $K$ | 2.957 ± 0.032 GPa | Rae y Brown (2016) | medido |
| Coeficiente de Poisson $\nu$ | 0.4077 ± 0.0004 | Rae y Brown (2016) | medido |
| Módulo longitudinal $M = \rho C_L^2$ | 3.73 GPa | | calculado |
| $E$ y $\nu$ cuasiestáticos, 5×10⁻³ s⁻¹ | 0.58 GPa; 0.40 | Rae y Dattelbaum (2004) | medido |
| Viscosidad del fundido $\eta$ | 10¹¹ a 10¹² Pa·s | Wu et al. (2025) | inferido |
| Velocidad del sonido del fundido $C_{s,f}$ | sin medición | | pendiente |

> **Síntesis de la sección 3:** Las propiedades térmicas de Wu solo están validadas a 298 K; en el fundido declaro el intervalo de difusividad de 1.6×10⁻⁸ a 1.14×10⁻⁷ m²/s y lo propago. Las propiedades acústicas del sólido están medidas; las del fundido no.
>
> **Vacío que cierra:** "Rango de validez de las propiedades del fundido", Paso 1 (S1.1), tipo B, de forma parcial: estado epistémico de las funciones, intervalo de $a_a$ en el dominio del pulso y su propagación a $\tau_0$ y a Da. El cierre completo requiere medir $\lambda_a(T)$ por encima de 600 K.

## 4. Del enlace roto a la masa perdida: los relojes del material

La sección 1 distinguió tres fenómenos: la ruptura de enlaces, la fragmentación y la liberación de especies. Solo el último transfiere masa al entorno. La Ec. 2.15 de Wu supone que todo volátil generado sale en el instante en que se genera (S6.2). Para saber cuándo es cierto hay que describir los volátiles con su propio balance y comparar los relojes del material.

### Balance de volátiles y definición de los relojes

#### Ecuaciones

El balance local de volátiles separa la generación química del transporte:

$$\frac{\partial \rho_v}{\partial t} + \nabla\cdot J_v = \dot\omega_v$$

| Término | Qué es | Unidades |
|---|---|---|
| $\rho_v$ | concentración másica de volátiles disueltos o atrapados en el fundido | kg/m³ |
| $J_v$ | flujo másico de volátiles | kg/(m²·s) |
| $\dot\omega_v$ | generación volumétrica neta, $k(T)~\rho$ en la cinética de Wu | kg/(m³·s) |
| $j_m$ | flujo másico que cruza la superficie hacia el entorno | kg/(m²·s) |
| $m$ | masa de la fase condensada, incluidos los volátiles atrapados | kg |

La masa perdida es la que cruza la superficie:

$$-\frac{dm}{dt} = \int_{S(t)} j_m~dS$$

La Ec. 2.15 de Wu iguala $j_m$ a la integral de $\dot\omega_v$ sobre el fundido. El balance muestra que esa igualdad exige que el transporte sea mucho más rápido que la generación. La comparación es entre relojes, y el material tiene seis.

#### Valores, estado e interpretación

| Reloj | Expresión | Qué compara |
|---|---|---|
| $\tau_0$ | $3a/C_s^2$ (Chester, 1963) | relajación del flujo de calor; decide si basta la ley de Fourier |
| $\tau_{ac}(L)$ | $L/C_L$ | tránsito de una onda de esfuerzo; decide si los esfuerzos quedan confinados |
| $\tau_{th}(L)$ | $L^2/a$ | difusión del calor en una longitud $L$ |
| $\tau_{quim}(T)$ | $1/k(T) = 1/(A_p e^{-B_p/T})$ | generación de monómero |
| $\tau_{trans}(L)$ | $L^2/D_v$ | salida del monómero por difusión en una longitud $L$ |
| $\tau_{visc}$ | $\eta/G$ (Maxwell) | relajación viscosa; decide si el fundido fluye o responde como sólido |

### Tiempo de relajación térmica del sólido

#### Ecuaciones

Chester (1963, Ec. 12) obtuvo, combinando la velocidad de la onda térmica con la conductividad y la capacidad calorífica, que el tiempo de relajación del flujo de calor es $\tau = 3K/(s^2 C)$, con $K/C$ la difusividad y $s$ la velocidad del sonido. La Ec. 3.13 de Wu es fiel a ella:

$$\tau_0 = \frac{3~a}{C_s^2}$$

*Paso 1.* Con $a_c(298)$ y la velocidad longitudinal medida, el tiempo de relajación del sólido es

$$\tau_{0,s} = \frac{3(1.093\times10^{-7})}{(1312)^2} = 1.90\times10^{-13}~\text{s}$$

#### Valores, estado e interpretación

La incertidumbre de $C_L$, 0.38 %, se propaga duplicada a $\tau_0$, 0.76 %: $\tau_{0,s}$ = (1.90 ± 0.01)×10⁻¹³ s. La difusividad no tiene incertidumbre caracterizada, de modo que ese intervalo es parcial.

La Ec. 3.12 de Wu escribe que la onda térmica viaja al 55.7 % de la velocidad del sonido, donde Chester (1963, Ec. 8) da $1/\sqrt{3}$ = 57.7 %. Es una errata que no afecta al factor 3, porque la Ec. 12 de Chester combina directamente sus Ecs. 7 y 8. El valor de 7.5×10⁻¹³ s que el borrador anterior asignaba al sólido no corresponde al sólido, sino a la estimación del fundido que explico a continuación.

### De dónde sale la estimación del fundido

#### Ecuaciones

La relación de Chester aplicada al fundido necesita dos magnitudes que en el sólido están y en el fundido no: la difusividad y la velocidad del sonido. La estimación se construye con un supuesto para cada una.

*Difusividad.* Mi marco teórico reutiliza la del sólido, 1.093×10⁻⁷ m²/s. La Tabla 2.1 da en la fusión $a_a(600)$ = 1.14×10⁻⁷ m²/s, un 4 % mayor, de modo que en 600 K la elección es indiferente. A mayor temperatura deja de serlo, porque $a_a$ cae hasta 1.6×10⁻⁸ m²/s (sección 3).

*Velocidad del sonido.* El marco teórico supone $C_{s,f}$ = 656 m/s, la mitad de $C_L$, y lo describe como una pérdida del 50 % de la rigidez acústica. Conviene precisar qué significa: lo que se reduce a la mitad es la velocidad, y el módulo longitudinal, $M = \rho C^2$, cae mucho más:

$$\frac{M_f}{M_s} = \frac{\rho_a(600)~C_{s,f}^2}{\rho~C_L^2} = \frac{(1650)(656)^2}{(2168.9)(1312)^2} = 0.19$$

El supuesto equivale a que el fundido conserve el 19 % de la rigidez longitudinal del sólido: 0.71 GPa frente a 3.73 GPa. Tres argumentos del marco teórico respaldan ese orden de magnitud sin fijarlo. Primero, el número de Deborah: con $\tau_{visc}$ de 172 a 1718 s el fundido no relaja en la escala del pulso, y el tiempo de Rouse de un segmento entre entrelazamientos, de 38 µs en el caso más rápido, indica que responde en régimen vítreo y no en el plateau de entrelazamiento, cuyo módulo sería dos o tres órdenes de magnitud menor. Segundo, el parámetro de Hartmann y Haque del fundido, $B_0$ = 3.64 GPa (Van Krevelen, 1997), casi duplica el que predice la tendencia general de los polímeros, lo que sugiere que el PTFE resiste el ablandamiento al fundir. Tercero, el orden esméctico residual del fundido (Starkweather, 1979), cita que todavía no he verificado. Ninguno de los tres mide $C_{s,f}$.

*Comprobación de consistencia.* El supuesto debe cumplir el criterio de Mullis (1997), $v < 0.5~C_h$, para que el frente no avance más rápido que la onda térmica. Con $C_h = C_{s,f}/\sqrt{3}$ = 379 m/s y la velocidad local del material en la superficie, $\dot m/\rho_a$ = 0.15 m/s con el flujo másico de mis simulaciones (S9.3), la razón es 4×10⁻⁴. La comprobación dice que el supuesto no conduce a un régimen imposible, no que sea correcto.

*Paso 2.* Con estos dos supuestos, el tiempo de relajación del fundido es

$$\tau_{0,f} = \frac{3~a_f}{C_{s,f}^2} = \frac{3(1.093\times10^{-7})}{(656)^2} = 7.6\times10^{-13}~\text{s}$$

y con $a_a(600)$ resulta 8.0×10⁻¹³ s.

#### Valores, estado e interpretación

La sensibilidad al supuesto es fuerte, porque $\tau_0 \propto C_{s,f}^{-2}$:

| $C_{s,f}$ [m/s] | $M_f/M_s$ | $\tau_{0,f}$ con $a$ = 1.093×10⁻⁷ m²/s | $\tau_{0,f}$ con $a_a(600)$ |
|---|---|---|---|
| 400 | 0.07 | 2.1×10⁻¹² s | 2.2×10⁻¹² s |
| 500 | 0.11 | 1.3×10⁻¹² s | 1.4×10⁻¹² s |
| 656 | 0.19 | 7.6×10⁻¹³ s | 8.0×10⁻¹³ s |
| 1000 | 0.44 | 3.3×10⁻¹³ s | 3.4×10⁻¹³ s |
| 1312 | 0.76 | 1.9×10⁻¹³ s | 2.0×10⁻¹³ s |

Con $a_a(1203)$ y 656 m/s, el valor baja a 1.1×10⁻¹³ s. En conjunto, $\tau_{0,f}$ queda entre 10⁻¹³ y 2×10⁻¹² s.

| Magnitud | Valor | Origen | Estado |
|---|---|---|---|
| $\tau_{0,s}$ | (1.90 ± 0.01)×10⁻¹³ s | Paso 1; incertidumbre solo de $C_L$ | calculado |
| $C_{s,f}$ | 656 m/s ($C_L/2$) | supuesto del marco teórico | inferido |
| $\tau_{0,f}$ | 7.6×10⁻¹³ s (10⁻¹³ a 2×10⁻¹² s) | Paso 2 y tabla de sensibilidad | inferido |
| $\sqrt{a~\tau_0}$ | 0.14 nm (sólido); 0.3 a 0.5 nm (fundido) | | calculado |

La conclusión física no depende del supuesto. Incluso en el extremo de 2×10⁻¹² s, la longitud de relajación, menor que 0.5 nm, es seis veces más pequeña que la piel de reacción de 3 nm, y el tiempo es cinco órdenes de magnitud menor que el ancho del pulso de flujo másico, 0.3 µs. Para el arco basta la conducción de Fourier en ambas fases; la diferenciación de $\tau_0$ por fase solo tiene consecuencias en pulsos de picosegundos a nanosegundos. En el arco, además, el margen del criterio de Mullis es de tres órdenes de magnitud, mucho mayor que en el láser del marco teórico.

### Los relojes en la escala del pulso

#### Ecuaciones

Evalúo los relojes con las longitudes que la auditoría identificó: la piel de reacción, $\delta_r \approx$ 3 nm (S9.3); la longitud de difusión térmica en 1 µs, 0.18 µm (S1.1); y el espesor fundido a 2 µs, 0.34 µm (S9.3). La temperatura de referencia es 1440 K, la máxima superficial de la Fig. 2.9. La ventana del pulso va del ancho del pulso de flujo másico, 0.3 µs, a la resolidificación, unos 30 µs (S7.5).

![Relojes del material evaluados en la escala del pulso](../animaciones/fisica_relojes.svg)

#### Valores, estado e interpretación

| Reloj | Valor | Longitud o temperatura | Estado |
|---|---|---|---|
| $\tau_{quim}$ | 4.0×10⁻⁸ s | 1500 K | calculado |
| $\tau_{quim}$ | 1.3×10⁻⁷ s | 1440 K | calculado |
| $\tau_{quim}$ | 2.9×10⁻⁶ s | 1300 K | calculado |
| $\tau_{quim}$ | 4.2×10⁻⁵ s | 1200 K | calculado |
| $\tau_{quim}$ | 2.6×10⁶ s | 700 K (S7.5) | calculado |
| $\tau_{th}$ | 2.6×10⁻¹⁰ s | $\delta_r$ = 3 nm | calculado |
| $\tau_{th}$ | 3.4×10⁻⁶ s | 0.34 µm | calculado |
| $\tau_{ac}$ | 2.3×10⁻¹² s (4.5×10⁻¹² s con $C_{s,f}$) | $\delta_r$ | calculado |
| $\tau_{ac}$ | 2.6×10⁻¹⁰ s (5.2×10⁻¹⁰ s con $C_{s,f}$) | 0.34 µm | calculado |
| $\tau_{trans}$ | 8.9×10⁻¹⁰ a 8.9×10⁻⁷ s | $\delta_r$, $D_v$ de 10⁻⁸ a 10⁻¹¹ m²/s | inferido |
| $\tau_{visc}$ | 172 a 1718 s | $G$ del sólido como sustituto | inferido |
| Tiempo de residencia en la piel | 2.0×10⁻⁸ s | $\delta_r~\rho_a/\dot m$ (sección 5) | calculado |

La jerarquía tiene tres lecturas. La primera es mecánica: la onda de esfuerzo cruza la zona calentada en menos de un nanosegundo, mientras que el calentamiento de esa zona tarda microsegundos. Los esfuerzos termoelásticos no quedan confinados y se relajan mientras se generan; descarto la fractura por confinamiento de esfuerzos como fuente de partículas en el arco, lo que es una inferencia mía.

La segunda es reológica: con $\tau_{visc}$ de minutos, el número de Deborah en el pulso es de 10⁹ a 10¹⁰; el fundido no fluye durante la descarga, responde como un sólido y, si se rompe, se fragmenta en lugar de escurrir.

La tercera es la decisiva: de los relojes que comparten la ventana del pulso, $\tau_{th}$, $\tau_{quim}$ y $\tau_{trans}$, el único sin dato es $\tau_{trans}$, y su intervalo cubre tres órdenes de magnitud alrededor del tiempo de residencia en la piel. El cociente de ambos es el número de Damköhler de la sección 5.

La misma jerarquía precisa S7.5. A 700 K, $\tau_{quim}$ es de 2.6×10⁶ s: después de la descarga ya no se genera monómero. Una pérdida de masa tardía solo puede provenir, entonces, de volátiles generados durante el pulso que no salieron a tiempo y quedaron atrapados en el fundido. Esa acumulación exige que el transporte controle la liberación, es decir, Da > 1. Es una inferencia mía que conecta el retardo de ablación con el régimen de la piel.

[Ver simulación del bloque del material](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/fisica_material.ipynb)

> **Síntesis de la sección 4:** $\tau_{0,s}$ = 1.90×10⁻¹³ s y $\tau_{0,f}$ ≈ 7.6×10⁻¹³ s (estimado, entre 10⁻¹³ y 2×10⁻¹² s) confirman que Fourier basta para el arco. En la ventana del pulso compiten la difusión del calor, la generación de monómero y su salida; solo la salida carece de dato.
>
> **Vacío que cierra:** "Conducción no-Fourier", Paso 0 (S0.12), tipo C, confirmado como resuelto con $\tau_{0,s}$ corregido y todo el intervalo de $\tau_{0,f}$. "Retardo de ablación", Paso 7 (S7.5), tipo C: el reloj químico descarta la generación tardía y reduce la ablación tardía a la liberación de volátiles atrapados. "Emisión de partículas", Paso 0 (S0.10), tipo C, de forma parcial: descarta el confinamiento de esfuerzos y establece que el fundido responde como sólido.

## 5. Número de Damköhler en la piel de reacción

La reacción no ocurre en todo el fundido, sino en una piel junto a la superficie: la tasa de Arrhenius cae un factor $e$ cuando la temperatura baja $T_s^2/B_p$, unos 50 K a 1440 K, y el gradiente térmico convierte esa diferencia de temperatura en una longitud. Allí compiten la generación y la salida del monómero, y su cociente decide si el supuesto de liberación inmediata de Wu es válido.

### Derivación

#### Ecuaciones

*Paso 1.* El espesor de la piel de reacción, con $G$ el gradiente de temperatura en la superficie (S9.3), es

$$\delta_r = \frac{T_s^2}{B_p~G}$$

*Paso 2.* En la superficie, el gradiente lo fija el flujo conducido. En un régimen de ablación cuasiestacionario, ese flujo sostiene la ablación: cada kilogramo que sale ha absorbido el calor sensible del sólido y del fundido, el calor latente y la entalpía de despolimerización, que agrupo en un calor efectivo de ablación $Q^*$:

$$q_c = \lambda_a~G = \dot m~Q^*$$

*Paso 3.* Un elemento de material atraviesa la piel con la velocidad local $\dot m/\rho_a$; su tiempo de residencia es el tiempo químico disponible. El monómero generado en la piel debe difundir una distancia $\delta_r$ para salir:

$$\tau_{quim} = \frac{\delta_r~\rho_a}{\dot m}, \qquad \tau_{trans} = \frac{\delta_r^2}{D_v}$$

*Paso 4.* El número de Damköhler es su cociente:

$$Da = \frac{\tau_{trans}}{\tau_{quim}} = \frac{\delta_r~\dot m}{\rho_a~D_v}$$

*Paso 5.* Con los Pasos 1 y 2, el flujo másico se cancela:

$$Da = \frac{\lambda_a~T_s^2}{B_p~\rho_a~Q^*~D_v} = \underbrace{\frac{a_a}{D_v}}_{Le} \cdot \underbrace{\frac{C_a~T_s^2/B_p}{Q^*}}_{\varepsilon}$$

#### Valores, estado e interpretación

El número de Lewis, $Le = a_a/D_v$, mide cuánto más rápido difunde el calor que el monómero. El factor $\varepsilon$ es el cociente entre la anchura en temperatura de la reacción, $T_s^2/B_p$, y la temperatura equivalente de la energía de ablación, $Q^*/C_a$; es también la razón entre el espesor de la piel de reacción y el de la capa térmica. La piel es más delgada que la capa térmica un factor $\varepsilon$, pero el monómero difunde más lento que el calor un factor $Le$; Da es el producto de ambos efectos.

Que Da no dependa de la intensidad de la fuente tiene una razón de escala. Al aumentar la densidad de flujo, el gradiente crece y la piel se adelgaza, $\delta_r \propto 1/\dot m$; el tiempo de residencia se acorta como $\delta_r/\dot m \propto 1/\dot m^2$, y el tiempo de difusión, como $\delta_r^2 \propto 1/\dot m^2$. Los dos relojes se aceleran igual. La fuente solo entra a través de $T_s$, en $\varepsilon$ y en $a_a(T_s)$.

El borrador anterior usaba la densidad del sólido inicial en el denominador. Con la velocidad local del material, la densidad que corresponde es la del fundido, y la identidad $\lambda_a/(\rho_a C_a) = a_a$ es exacta.

### Calor efectivo de ablación y factor de forma

#### Ecuaciones

*Paso 6.* A 1440 K, con $C_a$ = 1844 J/(kg·K) y $Q^*$ = 3.12×10⁶ J/kg (tabla de la derecha), el factor de forma es

$$\varepsilon = \frac{(1844)(1440)^2/41~769}{3.12\times10^6} = \frac{49.6~\text{K}}{1691~\text{K}} = 0.029$$

dentro del intervalo de 0.02 a 0.04 del borrador anterior.

#### Valores, estado e interpretación

| Término de $Q^*$ a 1440 K | Expresión | Valor | Estado |
|---|---|---|---|
| calor sensible del sólido | $\int_{300}^{600} C_c~dT$ | 3.65×10⁵ J/kg | calculado |
| calor latente de fusión | $H_m$ | 5.86×10⁴ J/kg | inferido (Tabla 2.1) |
| calor sensible del fundido | $\int_{600}^{1440} C_a~dT$ | 1.32×10⁶ J/kg | calculado |
| entalpía de despolimerización | $H_p(1440)$ | 1.37×10⁶ J/kg | calculado |
| total | $Q^*$ | 3.12×10⁶ J/kg | calculado |

### El umbral de $D_v$

#### Ecuaciones

El régimen cambia en Da = 1, es decir, en $D_v^* = a_a~\varepsilon$. Lo evalúo por dos vías: la fórmula del Paso 5 y la definición del Paso 4 con los números de mis simulaciones, $\dot m$ = 156 kg/(m²·s) (S6.3, con C5 y C6), $\rho_a(1440)$ = 1062 kg/m³ y $\delta_r$ = 3 nm.

*Paso 7.* Por la fórmula del Paso 5, a 1440 K,

$$D_v^* = (3.38\times10^{-8})(0.029) = 9.9\times10^{-10}~\text{m}^2/\text{s}$$

*Paso 8.* Por la definición del Paso 4,

$$D_v^* = \frac{\delta_r~\dot m}{\rho_a} = \frac{(3\times10^{-9})(156)}{1062} = 4.4\times10^{-10}~\text{m}^2/\text{s}$$

Las dos vías difieren un factor 2.2, y la diferencia tiene un origen identificable: el Paso 2 supone ablación cuasiestacionaria, pero en el máximo del pulso $\dot m Q^*$ = 4.9×10⁸ W/m², menos de la mitad de la densidad de flujo del arco, 1.1×10⁹ W/m²; el resto todavía calienta el interior. El mismo origen explica que el tiempo de residencia, 20 ns, sea seis veces menor que $1/k(1440)$ = 0.13 µs: la estimación de $\delta_r$ con el flujo total sobrestima el gradiente. Las dos vías acotan el umbral:

$$D_v^* \approx 0.4~\text{a}~1\times10^{-9}~\text{m}^2/\text{s} \qquad (T_s = 1440~\text{K})$$

#### Valores, estado e interpretación

Con la temperatura, el umbral sigue sobre todo a la difusividad del fundido:

| $T_s$ [K] | $Q^*$ [J/kg] | $\varepsilon$ | $a_a$ [m²/s] | $D_v^*$ [m²/s] |
|---|---|---|---|---|
| 1200 | 2.76×10⁶ | 0.021 | 1.6×10⁻⁸ | 3.4×10⁻¹⁰ |
| 1300 | 2.90×10⁶ | 0.024 | 1.9×10⁻⁸ | 4.7×10⁻¹⁰ |
| 1400 | 3.05×10⁶ | 0.028 | 2.8×10⁻⁸ | 7.9×10⁻¹⁰ |
| 1440 | 3.12×10⁶ | 0.029 | 3.4×10⁻⁸ | 9.9×10⁻¹⁰ |
| 1500 | 3.21×10⁶ | 0.032 | 4.4×10⁻⁸ | 1.4×10⁻⁹ |

El umbral de 2×10⁻⁹ m²/s del borrador anterior salía de la difusividad del sólido a 298 K. En la piel, que está fundida y a más de 1200 K, la difusividad es de tres a siete veces menor, y el umbral baja en la misma proporción.

### El rango de $D_v$ y la caída de régimen

#### Ecuaciones

No tengo un valor de $D_v(T)$ para el C₂F₄ en PTFE fundido. Declaro un intervalo por analogía: de 10⁻¹¹ m²/s, orden de la difusión de moléculas pequeñas en fundidos poliméricos, a 10⁻⁸ m²/s, orden de un líquido de baja viscosidad a alta temperatura. No tengo una fuente específica para este sistema; el intervalo es inferido y su cita queda pendiente.

La viscosidad macroscópica no sirve para acotarlo. La relación de Stokes y Einstein, $D = k_B T/(6\pi\eta r)$, con $\eta$ = 10¹¹ Pa·s, 600 K y un radio molecular de 0.25 nm, daría 2×10⁻²³ m²/s, un valor sin sentido físico. La difusión de una molécula pequeña depende del volumen libre local y está desacoplada de la reptación de cadenas completas que fija $\eta$; es una inferencia mía coherente con el régimen vítreo de la sección 4.

En estado estacionario, el balance de la sección 4 da en la piel $\rho_v \approx \dot\omega_v~\tau_{trans}$ con $\dot\omega_v = \rho_a/\tau_{quim}$, de modo que la fracción de volátiles disueltos es el propio número de Damköhler mientras sea menor que uno:

$$\frac{\rho_v}{\rho_a} \approx \frac{\tau_{trans}}{\tau_{quim}} = Da$$

| $D_v$ [m²/s] | $\tau_{trans}(\delta_r)$ | Da (Paso 5, 1440 K) | Da (Paso 4) | Régimen |
|---|---|---|---|---|
| 10⁻¹¹ | 0.89 µs | 99 | 44 | control por transporte |
| 10⁻¹⁰ | 89 ns | 9.9 | 4.4 | mixto, cerca del transporte |
| 10⁻⁹ | 8.9 ns | 0.99 | 0.44 | mixto |
| 10⁻⁸ | 0.89 ns | 0.099 | 0.044 | control químico |

#### Valores, estado e interpretación

Da es inversamente proporcional a $D_v$, de modo que las tres décadas del intervalo se traducen en tres décadas de Da, de unos 100 a unos 0.1. La frontera Da = 1 cae en el centro del intervalo, en torno a 10⁻⁹ m²/s. Esa caída de régimen tiene un significado físico preciso en cada extremo.

Con $D_v$ alto, Da ≪ 1: el monómero recorre los 3 nm de la piel en menos de un nanosegundo, mucho antes de que el material la atraviese, en unos 20 ns. La fracción de volátiles disueltos se mantiene pequeña, todo lo que se genera sale y la Ec. 2.15 de Wu es válida: el supuesto de liberación inmediata (S6.2) corresponde al límite Da → 0.

Con $D_v$ bajo, Da ≫ 1: el monómero generado no alcanza a salir mientras el material cruza la piel. La fracción de volátiles disueltos crece hasta el orden de la unidad, y la salida de masa queda limitada por la difusión, de modo que $j_m$ es menor que la integral de $\dot\omega_v$. El monómero atrapado está, además, enormemente sobresaturado: a más de 1200 K su presión de equilibrio supera en mucho la del entorno. Mi inferencia es que la acumulación termina en nucleación de burbujas en el fundido y en la eyección de fragmentos de un material que responde como sólido (sección 4). Esa es una vía física hacia la masa no vaporizada y hacia la pérdida de masa después del pulso, los dos mecanismos que el modelo de Wu no contiene (S0.10 y S7.5). La afirmación es cualitativa; la capa 2 del modelo de `04_acople.md` es la que debe cuantificarla.

El régimen intermedio, Da ≈ 1, es el más probable con la información actual y también el que menos admite simplificaciones: ni la liberación inmediata ni la acumulación completa describen el proceso, y el balance de volátiles debe resolverse explícitamente.

[Ver simulación del bloque del material](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/fisica_material.ipynb)

> **Síntesis de la sección 5:** $Da = (a_a/D_v)~\varepsilon$, con $\varepsilon$ = 0.029 a 1440 K, no depende de la intensidad de la fuente. El umbral está en $D_v^*$ ≈ 0.4 a 1×10⁻⁹ m²/s, en el centro del intervalo plausible, de modo que el régimen pasa del control por transporte (Da ≈ 100) al control químico (Da ≈ 0.1) dentro de la incertidumbre actual.
>
> **Vacío que cierra:** "Liberación inmediata del monómero", Pasos 0 y 6 (S0.8 y S6.2), Ec. 2.15, tipo C: Da da el criterio de validez del supuesto de Wu (Da ≪ 1) y la forma de la extensión cuando no se cumple. El cierre numérico depende de $D_v(T)$, el pendiente crítico del bloque. La piel de 3 nm coincide con la longitud que la malla debe resolver (S9.3, tipo B, tratada en C10).

## 6. Mapa de regímenes

El mapa reúne las secciones 3 a 5 en el plano formado por el coeficiente de difusión del monómero y la difusividad térmica del fundido. Con $\varepsilon$ fijo, las curvas de Da constante son rectas de pendiente uno en escala logarítmica.

### El dominio plausible frente a la frontera Da = 1

#### Ecuaciones

El rectángulo punteado es el dominio plausible: en abscisas, el intervalo declarado de $D_v$; en ordenadas, el de $a_a$ que la Tabla 2.1 recorre entre 600 y 1440 K. Las fronteras de las regiones son

$$a_a = \frac{Da~D_v}{\varepsilon}, \qquad Da = 0.1,~1,~10$$

![Mapa de regímenes de la piel de reacción en el plano de los coeficientes de difusión](../animaciones/fisica_regimenes.svg)

#### Valores, estado e interpretación

| Región | Condición | Qué ocurre | Relación con Wu |
|---|---|---|---|
| Control químico | Da < 0.1 | todo el monómero sale al generarse | Ec. 2.15 válida |
| Mixto | 0.1 ≤ Da ≤ 10 | parte del monómero queda disuelto | requiere el balance de volátiles |
| Control por transporte | Da > 10 | acumulación, sobresaturación, posible eyección | física ausente (S0.10, S7.5) |

La frontera Da = 1 atraviesa el dominio plausible por su centro, y el punto marcado, a 1440 K, cae sobre ella con $D_v \approx$ 10⁻⁹ m²/s. Leído desde el material, el mapa dice que la incertidumbre sobre el régimen no viene de la fuente de calor ni de la cinética, cuyos parámetros entran en $\varepsilon$ con una dependencia débil, sino de una sola propiedad de transporte que no está medida. Una estimación de $D_v(T)$ con una incertidumbre menor que un orden de magnitud bastaría para decidir el régimen.

Mientras no exista, hay dos observables que lo restringen: la masa por pulso, porque mis simulaciones con liberación inmediata dan de 80 a 152 µg frente a unos 37 µg inferidos de las figuras de Wu (S6.6), y la fracción de masa emitida como partículas después de la descarga, que según mi marco teórico llega al 40 % a 50 % en PPT de arco (Spanjers et al., 1998).

> **Síntesis de la sección 6:** El supuesto de Wu ocupa la región de control químico; el dominio plausible del PTFE fundido se extiende a ambos lados de Da = 1, y lo decide $D_v(T)$.
>
> **Vacío que cierra:** Síntesis de los vacíos de tipo C de las secciones 4 y 5: ubica el supuesto de Wu en el mapa, identifica $D_v(T)$ como el dato que decide el régimen y propone las observables que lo restringen.

## Resumen de pendientes del bloque

| Pendiente | Qué falta | Sección |
|---|---|---|
| $D_v(T)$ del C₂F₄ en PTFE fundido | un valor o un intervalo con fuente; hoy, inferido de 10⁻¹¹ a 10⁻⁸ m²/s | 5 y 6 |
| Velocidad del sonido del fundido | medición ultrasónica; hoy, supuesto de 656 m/s | 4 |
| $\lambda_a(T)$ por encima de 600 K | medición independiente; hoy, ajuste sin trazabilidad | 3 |
| Cristalinidad $X_c$ | densidad amorfa con fuente y porosidad; no tengo el cálculo previo | 2 |
| Entalpías de formación de Giannetti (2005) | verificación en la fuente primaria | 1 |
| Ciclo termoquímico de polimerización (371.8 kJ/mol) | auditoría del cálculo | 1 |
| Cinética de Siegle et al. (1964) y Madorsky et al. (1953) | verificación de la fuente y de la coherencia entre $A$, $B$ y $E_a$ | 1 |
| Energía del enlace π del C₂F₄ (240 kJ/mol implícita) | contraste con un valor independiente | 1 |
| Cita de Starkweather (1979) | verificación, señalada en el marco teórico | 4 |

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, caps. 2 y 3. Springer (CC BY 4.0). Tablas 2.1 y 3.1; Ecs. 3.12 y 3.13.
- Clark, E. S. (1999). The molecular conformations of polytetrafluoroethylene: forms II and IV. *Polymer*, 40(16), 4659 a 4665. https://doi.org/10.1016/S0032-3861(99)00109-3
- Rae, P. J. y Brown, E. N. (2016). Medición ultrasónica de las velocidades del sonido y picnometría de helio del PTFE 7C. Citado a través de mi marco teórico; cotejo bibliográfico pendiente.
- Rae, P. J. y Brown, E. N. (2005); Rae, P. J. y Dattelbaum, D. M. (2004). Módulos del PTFE frente a la temperatura y a la tasa de deformación. Citados a través de mi marco teórico.
- Giannetti, E. (2005). *Journal of Fluorine Chemistry*, 126, 625 a 632. Entalpías de formación en fase gaseosa; verificación primaria pendiente.
- Chester, M. (1963). Second sound in solids. *Physical Review*, 131, 2013 a 2015. Ecs. 8 y 12.
- Bondi, A. (1964). Radios de van der Waals. Citado a través de mi bloque de cálculos.
- Mullis, A. M. (1997); Van Krevelen, D. W. (1997); Starkweather, H. W. (1979); Spanjers, G. G. et al. (1998); Zhang et al. (2017); Ou et al. (2018); Yu et al. (2025). Citados a través de mi marco teórico (versión del 16 nov 2026).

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


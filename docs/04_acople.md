# Acople: del modelo de Wu a un modelo anclado en el material

Cómo se cierran los vacíos que deja la auditoría del modelo de Wu (`01_modelo_wu.md`) con la física del material
(`03_fisica_material.md`).

*Documento en construcción: la tabla de vacíos crece con cada paso auditado.*

## 1. Tipos de vacío

| Tipo | Qué es | Cómo se cierra |
|---|---|---|
| A | error de escritura: la física es correcta pero la ecuación está mal escrita | una corrección en `02_correcciones.md` |
| B | dato sin anclar: el parámetro existe pero sin fuente o sin rango | el bloque del material |
| C | física ausente: el modelo no tiene el mecanismo | el modelo nuevo de tiempos característicos |

## 2. Vacíos identificados

| Vacío | Dónde (Wu) | Tipo | Cómo se cierra | Verificación |
|---|---|---|---|---|
| Signos de las Ecs. 2.1 y 2.4 | Paso 3 | A | C3 | no aplica |
| Energía del arco contada dos veces | Paso 3 | A | C4 | balance de energía |
| Rango de validez de las propiedades del fundido | Paso 1 (S1.1) | B | bloque del material | sensibilidad de la ablación |
| Densidad de referencia sin fuente | Paso 1 (S1.5) | B | densidad del material inicial (C1) | recesión |
| Coeficiente de reflexión no reportado | Paso 1 (S1.6) | B | escenario con sensibilidad | tiempo hasta 600 K |
| Fracción de energía al arco (5 %) | Paso 2 (S2.8) | B | inferencia con datos del motor | masa por pulso |
| Signo igual omitido en la Ec. 2.6 | Paso 4 (S4.1) | A | C5 | no aplica |
| Término convectivo de la Ec. 2.10: signo y dimensiones | Paso 4 (S4.7 y S4.8) | A | C3 y C5 | no aplica |
| Calor específico $C_s$ y referencia de temperatura | Paso 4 (S4.9 y S4.10) | B | propuesta de C5; energía sensible del fundido en el bloque del material | $T_s$ máxima y flujo másico |
| Flujo del arco sumado en la interfaz | Paso 5 (S5.3) | A | C6 | espesor fundido frente a la Fig. 2.10 |
| $\rho_m$, $k_{mc}$ y $k_{ma}$ sin valor | Paso 5 (S5.2) | B | Tabla 2.1 evaluada en $T_m$ (C6) | no aplica |
| Recesión contada dos veces en la Ec. 2.13 | Paso 5 (S5.5) | A | C7 | espesor fundido |
| Masa por pulso dependiente de $R_r$ y de la densidad de flujo | Paso 6 (S6.6) | B | escenario con sensibilidad (C2) | masa por pulso |
| Subíndices de la etapa de enfriamiento y $Q_m$ sin definir | Paso 7 (S7.1 y S7.2) | A | C8 | no aplica |
| $T_\infty$ no reportada | Paso 7 (S7.3) | B | $T_0$ = 300 K (C8) | no aplica |
| Factor difusivo de la Ec. 2.26 sin el cuadrado | Paso 8 (S8.5) | A | C9 | no aplica |
| Transformación indefinida con espesor fundido nulo | Paso 8 (S8.2) | B | espesor inicial de una celda (C9) | no aplica |
| Malla sin $n_1$, $n_2$ ni orientación; $T_s$ sensible a la celda | Paso 9 (S9.2 y S9.3) | B | C10 | $T_s$ máxima frente a la malla |
| Validación sin fusión, fronteras móviles ni escala nanométrica | Paso 10 (S10.2 y S10.3) | B | validación propia contra las Figs. 2.9 y 2.10 (capa 1) | espesor fundido, $T_s$ |
| Diferencia de entalpía de Kemp no reportada | Paso 10 (S10.5) | B | entalpía del bloque del material | Fig. 2.7 |
| Inductancias del estudio paramétrico: totales, no externas | Paso 11 (S11.2) | B | lectura de la Fig. 2.11 | no aplica |
| Masa por pulso no reportada frente a la inductancia | Paso 11 (S11.4) | B | integración del flujo másico | masa por pulso del APPT de Pisa |
| Liberación inmediata del monómero | Pasos 0 y 6 (S0.8 y S6.2), Ec. 2.15 | C | $\tau_{trans}$ y Da | masa por pulso, acumulación |
| Emisión de partículas | Paso 0 (S0.10) | C | Da, $\tau_{ac}$, $\tau_{visc}$ | masa no vaporizada |
| Retardo de ablación | Paso 7 (S7.5) | C | $\tau_{quim}(T_s(t))$ frente a $\delta^2/a$ | ablación después del pulso |
| Conducción no-Fourier | Paso 0 (S0.12) | C, resuelto | $\tau_0$: despreciable para el arco | no aplica |

## 3. Arquitectura del modelo nuevo

1. **Capa 1, Wu corregido:** las ecuaciones de Wu con las correcciones C1 a Cn, verificadas contra sus propias figuras.
2. **Capa 2, extensiones:** una por cada vacío de tipo C, empezando por el balance de volátiles en el fundido,
   $\partial \rho_v/\partial t + \nabla\cdot J_v = \rho/\tau_{quim}$, con liberación en la superficie controlada por $\tau_{trans}$.
   El punto de entrada es el flujo másico del Paso 6 (Ecs. 2.14 a 2.15), donde Wu supone Da → 0.
3. **Interfaz con la fuente:** una sola entrada, el flujo $q''(t)$ en la superficie. Arco (este trabajo) o láser (trabajo futuro).

## 4. Acople por separación de variables: dos caminos para combinar los τ

El profesor Coral propone que el acople termine en una función de la forma $y(x,t) = X(x)~\Theta(t)$, cuya parte temporal contenga los dos regímenes del material a través de los tiempos característicos, escrita como una integral sobre una ventana de ancho τ. Propone además que los τ entren en el factor $A_p$ de $Q_p$: como $A_p$ es una frecuencia, puede reemplazarse por una frecuencia efectiva sin cambiar las unidades de $Q_p$ (W/m³), y ese término es la puerta por la que entra la física del material del PTFE (`03_fisica_material.md`).

Esta sección desarrolla esa propuesta para discutirla. Hay dos maneras de combinar dos tiempos característicos: en serie, cuando un proceso debe ocurrir después del otro, y en paralelo, cuando son dos vías para el mismo paso. Escribo las dos, con su significado físico, su efecto numérico sobre mi reproducción del modelo de Wu y el dominio donde cada una es correcta. Las cuentas están en `simulaciones/acople_tau.py` y en su notebook, `simulaciones/acople_tau.ipynb`.

### Separación de variables en la piel de reacción

#### Ecuaciones

Mido $x$ hacia el interior desde la superficie. Cerca de ella la temperatura cae linealmente, $T \approx T_s(t) - G~x$, y la exponencial de Arrhenius se puede linealizar alrededor de $T_s$:

$$e^{-B_p/T(x,t)} \approx e^{-B_p/T_s(t)}~e^{-x/\delta_r}, \qquad \delta_r = \frac{T_s^2}{B_p~G}$$

La generación de monómero queda, entonces, como el producto de una función de la posición por una función del tiempo:

$$\dot\omega_v(x,t) \approx \underbrace{e^{-x/\delta_r}}_{X(x)} \cdot \underbrace{\rho_a~k\big(T_s(t)\big)}_{\text{parte temporal}}$$

| Término | Expresión | Qué es |
|---|---|---|
| $X(x)$ | $e^{-x/\delta_r}$ | forma espacial: la piel de reacción |
| $k(T_s)$ | $A_p~e^{-B_p/T_s(t)}$ | frecuencia de reacción en la superficie, s⁻¹ |
| $\Theta(t)$ | amplitud de los volátiles disueltos | parte temporal de $\rho_v$, adimensional |
| $\rho_v(x,t)$ | $\rho_a~X(x)~\Theta(t)$ | volátiles disueltos en la piel, kg/m³ |

La separación no es exacta para la ecuación de calor completa, que es no lineal por las propiedades de la Tabla 2.1 y por la fuente de Arrhenius. Es una aproximación para el balance de volátiles dentro de la piel, y vale mientras $\delta_r$ cambie despacio frente al tiempo de transporte.

#### Valores, estado e interpretación

En el modelo de Wu, la masa generada por unidad de área es la integral de la generación sobre el fundido; con la forma separable, esa integral es $\rho_a~k(T_s)~\delta_r$. Invertida, da el espesor efectivo de la piel a partir de mi simulación:

$$\delta_{ef} = \frac{\dot m_{Wu}}{\rho_a(T_s)~k(T_s)}$$

| Instante | $T_s$ | $\dot m_{Wu}$ | $\delta_{ef}$ |
|---|---|---|---|
| 0.5 µs | 1454 K | 97 kg/(m²·s) | 9.0 nm |
| 0.72 µs (máximo) | 1470 K | 156 kg/(m²·s) | 10.7 nm |
| 1.0 µs | 1441 K | 101 kg/(m²·s) | 11.9 nm |
| 2.0 µs | 1388 K | 36 kg/(m²·s) | 12.3 nm |

El espesor efectivo cambia poco durante el pulso, de 9 a 12 nm, lo que respalda la separación. Es, sin embargo, tres o cuatro veces mayor que los 3 nm que estimé en S9.3 y en `03`, sección 5, con el gradiente que impone el flujo total del arco. Como Da es proporcional a $\delta_r$, el umbral de Da = 1 sube de 0.4 a 1×10⁻⁹ m²/s a 1.6×10⁻⁹ m²/s. Es un hallazgo de esta sección; no he modificado `03` y lo dejo para revisarlo.

### La función temporal: una integral de memoria

#### Ecuaciones

*Paso 1.* Si los volátiles disueltos conservan la forma $X(x)$, el balance de la sección 4 de `03` integrado sobre la piel da una ecuación para la amplitud: se genera a la frecuencia $k$ y se pierde por transporte con el tiempo $\tau_{trans} = \delta_r^2/D_v$:

$$\frac{d\Theta}{dt} = k\big(T_s(t)\big) - \frac{\Theta}{\tau_{trans}}$$

*Paso 2.* Con $\Theta(0) = 0$, su solución es la integral de Duhamel:

$$\Theta(t) = \int_0^t k\big(T_s(t')\big)~e^{-(t-t')/\tau_{trans}}~dt'$$

*Paso 3.* El flujo másico que sale es la masa disuelta en la piel dividida por el tiempo de transporte:

$$j_m(t) = \frac{\rho_a~\delta_r}{\tau_{trans}}~\Theta(t)$$

*Paso 4.* Si el transporte es instantáneo, $\tau_{trans} \to 0$, el núcleo de la integral se concentra en $t' = t$ y se recupera la Ec. 2.15 de Wu integrada sobre la piel:

$$j_m(t) \to \rho_a~\delta_r~k\big(T_s(t)\big) = \dot m_{Wu}(t)$$

*Paso 5.* Si el transporte es lento frente al pulso, la exponencial vale casi uno y el flujo es proporcional a toda la masa generada hasta ese instante; al apagarse la reacción, decae como

$$j_m(t) \propto e^{-t/\tau_{trans}}$$

#### Valores, estado e interpretación

La integral contiene los dos regímenes sin imponerlos: el material los elige según el cociente entre $\tau_{trans}$ y la duración de la generación, que es el número de Damköhler de `03`. Esta es mi lectura de la "función de forma integral de cero a τ": el núcleo $e^{-(t-t')/\tau_{trans}}$ solo da peso a la historia de un intervalo de ancho $\tau_{trans}$ antes de cada instante, de modo que la integral actúa como una ventana de memoria de ese ancho. Si el profesor Coral piensa en otra forma, por ejemplo un promedio de $0$ a $\tau$ con límite superior fijo, la estructura cambia y conviene precisarlo.

El Paso 5 es la parte nueva del acople: el decaimiento exponencial después del pulso es una ablación tardía que la cinética de Wu no produce, porque a 700 K $\tau_{quim}$ vale 2.6×10⁶ s (S7.5). En este modelo, la masa tardía no se genera tarde: se generó durante el pulso y sale tarde.

### Camino A: tiempos en serie

#### Ecuaciones

![Los dos caminos para combinar tiempos característicos](../animaciones/acople_caminos.svg)

*Cómo leer la animación.* Cada punto es una molécula, y cada espera es aleatoria, con distribución exponencial de media τ: dura en promedio τ, pero a veces mucho menos y a veces mucho más. Los tiempos son de la animación, en segundos, y no del PTFE.

*En serie.* Una molécula del polímero solo se pierde como gas si pasa por las dos etapas, una después de la otra. El punto rojo en el polímero representa una cadena que todavía no se ha roto y espera la reacción, en promedio $\tau_{quim}$ = 1.2 s; el punto naranja en el monómero representa el C₂F₄ ya formado y disuelto en el fundido, que espera a difundir hasta la superficie, en promedio $\tau_{trans}$ = 1.8 s; el punto azul es el monómero que sale, la masa que de verdad abandona el material. Como las dos esperas ocurren una tras otra, los tiempos se suman, y la espera media es 3.0 s.

Los puntos se acumulan en la caja del monómero porque el transporte es más lento que la reacción: las moléculas se amontonan antes del paso más lento. Es lo que ocurre en el PTFE cuando $Da = \tau_{trans}/\tau_{quim} > 1$: el monómero se genera más rápido de lo que puede salir y queda disuelto en la piel de reacción. En la animación, Da = 1.8/1.2 = 1.5, el régimen mixto.

*En paralelo.* La molécula ya es monómero disuelto y tiene dos formas alternativas de salir: difundir, con $\tau_{dif}$ = 2.4 s, o escapar en una burbuja, con $\tau_{burb}$ = 1.2 s. Los dos relojes corren a la vez y la molécula sale por la vía cuyo reloj termina primero. Se suman las frecuencias, no los tiempos, y la espera media, 0.8 s, es más corta que la de cualquiera de las dos vías por separado: tener dos salidas siempre acelera la salida. La vía más rápida gana con más frecuencia; la fracción que sale por difusión es

$$\frac{1/\tau_{dif}}{1/\tau_{dif} + 1/\tau_{burb}} = \frac{1}{3}$$

por eso aparecen más puntos rojos, de burbujas, que azules, de difusión.

*Medición frente a teoría.* Las cifras bajo la figura son promedios de pocas moléculas con esperas aleatorias. Con unas 60 moléculas, la incertidumbre esperada es de ±0.3 s en serie, de ±0.1 s en paralelo y de ±6 puntos porcentuales en la fracción por difusión; al dejar correr la animación, los promedios se acercan a la teoría.

*Qué significa para el acople.* La regla en serie corresponde a pasos sucesivos, romper el enlace y después liberar el monómero, y da $k_{ef} = k/(1+Da)$: controla el paso más lento. La regla en paralelo corresponde a vías alternativas del mismo paso, como la escisión C–C o C–F dentro de $A$, o la liberación por difusión o por burbujas: ahí sí se aplica $1/\tau = 1/\tau_1 + 1/\tau_2$. Los dos caminos conviven: en paralelo dentro de cada etapa, en serie entre etapas. La pregunta para el profesor Coral es si su τ cinético es una etapa posterior a la reacción, y entonces corresponde la regla en serie, o una vía alternativa, y entonces corresponde la regla en paralelo.

Un elemento de polímero pierde su masa solo si primero reacciona y después el monómero sale. Los dos pasos son sucesivos, y el tiempo medio total es la suma de los tiempos:

$$\tau = \tau_{quim} + \tau_{trans}$$

*Paso 6.* La frecuencia efectiva con que el polímero se convierte en gas liberado es

$$k_{ef} = \frac{1}{\tau_{quim} + \tau_{trans}} = \frac{k}{1 + Da}, \qquad Da = \frac{\tau_{trans}}{\tau_{quim}}$$

*Paso 7.* En la forma de Coral, el factor preexponencial efectivo es

$$A_{ef} = \frac{A_p}{1 + Da}$$

El lugar donde entra importa. El calor de despolimerización se absorbe cuando el enlace se rompe, no cuando el monómero sale; en la ecuación de energía, el sumidero conserva la frecuencia química, y la frecuencia efectiva entra en el flujo másico:

$$Q_p = -H_p~A_p~\rho_a~e^{-B_p/T} \quad \text{(W/m}^3\text{)}, \qquad \dot m = \int \frac{A_p}{1+Da}~\rho_a~e^{-B_p/T}~dx$$

#### Valores, estado e interpretación

Los dos límites de $k_{ef}$ son los dos regímenes de `03`: con Da ≪ 1, $k_{ef} = k$ y la ablación la controla la química (Wu); con Da ≫ 1, $k_{ef} = 1/\tau_{trans}$ y la controla el transporte. La regla en serie tiene, además, una propiedad que funciona como prueba de consistencia: $k_{ef}$ nunca es mayor que la menor de las dos frecuencias.

$k_{ef}$ no es, sin embargo, el límite estacionario de la integral de memoria. Con generación constante, la integral tiende a $j_m = \dot m_{Wu}$: en estado estacionario todo lo generado termina saliendo, y el transporte solo introduce un retraso. $k_{ef}$ describe otra cosa, la frecuencia con que un elemento recorre las dos etapas. Por eso las dos formas del camino en serie no son equivalentes, y la diferencia está en qué le ocurre al monómero en tránsito:

| Forma | Supuesto sobre el monómero en tránsito | Masa liberada como gas por pulso |
|---|---|---|
| integral de memoria (Pasos 1 a 3) | permanece disuelto y sale después por difusión | 80.3 µg para todo $D_v$ mientras exista fundido |
| compacta, $A_{ef} = A_p/(1+Da)$ | la fracción $Da/(1+Da)$ no sale como gas en ese paso | 73, 45, 13 y 2 µg para $D_v$ = 10⁻⁸, 10⁻⁹, 10⁻¹⁰ y 10⁻¹¹ m²/s |

La forma compacta no conserva la masa por sí sola: lo que no sale como gas debe contabilizarse en otra parte, como masa atrapada que sale después o como fragmentos. Si se adopta, hay que cerrar ese balance. La integral de memoria lo conserva por construcción y es la que uso en la comparación numérica.

Si $Da$ se escribiera dentro de $Q_p$, el modelo dejaría de retirar el calor de los enlaces que se rompen sin liberar masa de inmediato, y el balance de energía de la Ec. 2.10 dejaría de cerrar. Por eso propongo separar la frecuencia química, que va en la energía, de la efectiva, que va en la masa.

### Camino B: frecuencias en paralelo

#### Ecuaciones

Cuando dos procesos son vías alternativas para el mismo paso, cada uno basta por sí solo y las frecuencias se suman:

$$\frac{1}{\tau} = \frac{1}{\tau_1} + \frac{1}{\tau_2}$$

*Paso 8.* Aplicada a la reacción y al transporte, esta regla da

$$k_{ef} = k + \frac{1}{\tau_{trans}}, \qquad A_{ef} = A_p + \frac{e^{B_p/T}}{\tau_{trans}}$$

*Paso 9.* El flujo másico resulta

$$j_m = \dot m_{Wu}(t) + \frac{\rho_a~\delta_r}{\tau_{trans}}$$

El segundo término retira masa aunque la reacción esté apagada.

En el PTFE hay dos lugares donde la regla en paralelo sí es la correcta. El primero es la generación con dos canales de escisión: el C–C, dominante, y el C–F, que el marco teórico señala como activo a alta intensidad. Cualquiera de los dos inicia la degradación, y sus frecuencias se suman dentro de $A$:

$$k = A_{CC}~e^{-B_{CC}/T} + A_{CF}~e^{-B_{CF}/T}$$

El segundo es la liberación con dos vías: la difusión del monómero disuelto y el estallido de burbujas cuando el fundido se sobresatura.

$$\frac{1}{\tau_{lib}} = \frac{1}{\tau_{dif}} + \frac{1}{\tau_{burb}}$$

#### Valores, estado e interpretación

Aplicada a la secuencia generación y salida, la regla en paralelo no es física: el término $\rho_a \delta_r/\tau_{trans}$ no depende de la temperatura ni de la reacción, y retira polímero que nunca se despolimerizó. Con $D_v$ = 10⁻⁹ m²/s, la masa por pulso pasa de 80 µg a 1160 µg, y el flujo no se anula mientras haya fundido.

La regla en paralelo es, en cambio, la que corresponde a la idea de incorporar la física de los enlaces en $A$. La sección 1 de `03` da $D^\circ_{CC}$ = 409.2 kJ/mol y $D^\circ_{CF}$ = 530.5 kJ/mol; si las energías de activación de los dos canales guardaran una diferencia del orden de la de las entalpías de enlace, 121 kJ/mol, el canal C–F sería unas 10⁴ veces más lento a 1440 K y solo pesaría a temperaturas mayores. Esa diferencia es una inferencia mía, porque $D^\circ \neq E_a$; el canal C–F, además, no produce monómero sino radicales y flúor atómico, de modo que su masa y su entalpía son distintas.

Las dos vías de liberación conectan con el límite del modelo separable: con Da ≫ 1, la masa disuelta supera la que la piel puede contener ($\rho_v/\rho_a$ llega a 5 y a 8 en la tabla de la comparación numérica). Ese exceso indica que la difusión sola ya no basta y que se activa la vía de las burbujas, en paralelo con la difusión.

### Comparación numérica

#### Ecuaciones

Comparo los dos caminos con la historia de mi reproducción del modelo de Wu: convenciones D-2, correcciones C5 y C6, celdas de 8 nm y $R_r$ = 0. Con ella, $T_s$ máxima es 1470 K, el flujo másico máximo es 156 kg/(m²·s) a 0.72 µs y la masa por pulso es 80.3 µg sobre 6.75 cm². Uso $\delta_{ef}$ = 10.7 nm y los cuatro valores del intervalo de $D_v$ de `03`. El camino en serie se integra de forma exacta por tramos (Pasos 1 a 3); el camino en paralelo, con el Paso 9 mientras existe fundido, hasta 12.26 µs.

![Flujo másico que sale frente al tiempo: Wu frente a los dos caminos](../animaciones/acople_flujo.svg)

*Qué muestra la animación.* Cuánta masa sale del PTFE en cada instante del pulso, $j_m(t)$, cuando el monómero tarda en salir, comparada con el modelo de Wu, en el que sale apenas se forma. El trazo gris tenue es Wu: su máximo, 156 kg/(m²·s), ocurre hacia 0.7 µs, cuando la superficie alcanza 1470 K, y las dos jorobas siguientes siguen las oscilaciones de la corriente del arco. El trazo de color es el caso elegido, que se dibuja a medida que avanza el tiempo.

*La piel de reacción.* La franja gris es el polímero; la rosada, junto a la línea negra de la superficie, es la piel de reacción de unos 11 nm, que se ilumina mientras hay reacción. Los puntos a la derecha son el gas que sale, más numerosos cuanto mayor es $j_m$, y los círculos rojos dentro de la piel son burbujas, que aparecen cuando el monómero disuelto supera la masa que la piel puede contener. El indicador "monómero disuelto, $\rho_v/\rho_a$" mide cuánto monómero ya se formó pero sigue atrapado; la marca 1 indica que hay tanto monómero disuelto como masa tiene la piel.

*Botones "Cómo sale el monómero".* Cada uno es una forma de combinar los tiempos de la reacción y del transporte:

| Botón | Qué significa | Qué se observa |
|---|---|---|
| Serie: se forma y después sale | integral de memoria: el monómero queda disuelto y sale después por difusión; se suman los tiempos, $\tau = \tau_{quim} + \tau_{trans}$ | la masa total es la de Wu, 80.3 µg, pero sale más tarde y con un máximo menor |
| Serie compacta: $A/(1+Da)$ | se usa $A_{ef} = A_p/(1+Da)$ directamente en el flujo másico | sale menos gas; la tercera lectura muestra la masa en tránsito que la fórmula no cuenta |
| Paralelo: $1/\tau = 1/\tau_{quim} + 1/\tau_{trans}$ | la fórmula del profesor Coral con $\tau_{cin} = \tau_{trans}$: se suman las frecuencias | la curva no se apaga aunque la reacción se detenga; la tercera lectura muestra la masa retirada sin reacción |

*Botones "Difusión del monómero, $D_v$".* $D_v$ es el coeficiente de difusión del tetrafluoroetileno en el PTFE fundido, en m²/s: mide qué tan rápido el monómero atraviesa la piel para salir, y fija $\tau_{trans} = \delta^2/D_v$.

| Botón | $\tau_{trans}$ en la piel | Da | Régimen |
|---|---|---|---|
| 10⁻⁸ muy rápida | 11.5 ns | 0.16 | control químico: igual que Wu |
| 10⁻⁹ rápida | 0.115 µs | 1.6 | mixto: pequeño retraso |
| 10⁻¹⁰ lenta | 1.15 µs | 16 | control por transporte: el monómero se acumula y sale tarde |
| 10⁻¹¹ muy lenta | 11.5 µs | 160 | la piel se sobresatura; 31 de 80 µg quedan atrapados al resolidificarse |

*Lecturas y tiempo.* Bajo la figura se leen el tiempo, la masa liberada hasta ese instante frente a la de Wu, y un tercer dato que depende del camino: $j_m$ en serie, la masa sin contar en la forma compacta y la masa sin reacción en paralelo. El botón detiene la animación y el control deslizante recorre el tiempo.

*Un recorrido sugerido.* Con el camino en serie, $D_v$ = 10⁻⁸ m²/s reproduce a Wu; al bajar a 10⁻¹⁰ m²/s la curva se aplana y el indicador sube; con 10⁻¹¹ m²/s aparecen las burbujas y queda masa atrapada, que sería la ablación tardía que Wu no predice. Con el camino en paralelo y 10⁻⁹ m²/s, la masa crece sin límite. El valor de $D_v$ decide si el supuesto de Wu es válido o si aparecen masa atrapada y ablación tardía, y es el dato que falta medir (P-5).

#### Valores, estado e interpretación

| $D_v$ [m²/s] | $\tau_{trans}$ | Da | $j_m$ máximo [kg/(m²·s)] | mitad de la masa | liberada antes de resolidificar | atrapada | $\rho_v/\rho_a$ máximo | paralelo |
|---|---|---|---|---|---|---|---|---|
| Wu | 0 | 0 | 156 a 0.72 µs | 0.90 µs | 80.3 µg | 0 | 0 | no aplica |
| 10⁻⁸ | 11.5 ns | 0.16 | 156 a 0.74 µs | 0.90 µs | 80.3 µg | 0 | 0.16 | 10 870 µg |
| 10⁻⁹ | 0.115 µs | 1.6 | 143 a 0.85 µs | 1.01 µs | 80.3 µg | 0 | 1.5 | 1160 µg |
| 10⁻¹⁰ | 1.15 µs | 16 | 53 a 1.14 µs | 2.07 µs | 80.3 µg | 0.01 µg | 5.3 | 188 µg |
| 10⁻¹¹ | 11.5 µs | 160 | 8.4 a 3.64 µs | 9.16 µs | 49.1 µg | 31.2 µg | 7.9 | 91 µg |

En serie, la masa total no cambia mientras el fundido exista el tiempo suficiente: el transporte retrasa la salida y aplana el máximo, pero no la impide. Con $D_v$ = 10⁻¹⁰ m²/s, el máximo cae a un tercio y la mitad de la masa sale a 2.07 µs en lugar de 0.90 µs. Con $D_v$ = 10⁻¹¹ m²/s, 31 de los 80 µg siguen disueltos cuando el fundido se resolidifica: quedan atrapados o salen después, por la vía de burbujas o como fragmentos. La fracción, 39 %, cae en el intervalo de 40 % a 50 % de masa tardía de Spanjers et al. (1998); es una coincidencia numérica, no una validación.

En paralelo, la masa crece sin límite físico al aumentar $D_v$, lo que confirma que esa regla no corresponde a la secuencia generación y salida.

### Lo que propongo y lo que hay que decidir

#### Ecuaciones

Los dos caminos no compiten: se combinan. Dentro de cada etapa, las vías alternativas se suman en paralelo; entre etapas sucesivas, los tiempos se suman en serie:

$$\tau_{total} = \underbrace{\frac{1}{k_{CC} + k_{CF}}}_{\text{generación, en paralelo}} + \underbrace{\left(\frac{1}{\tau_{dif}} + \frac{1}{\tau_{burb}}\right)^{-1}}_{\text{liberación, en paralelo}}$$

En la ecuación de energía, el sumidero lleva la física de los enlaces con las frecuencias químicas de cada canal:

$$Q_p = -\rho_a \sum_i H_{p,i}~A_i~e^{-B_i/T} \quad \text{(W/m}^3\text{)}$$

y el flujo másico sale de la integral de memoria con el tiempo de liberación $\tau_{lib}$.

#### Valores, estado e interpretación

| Pregunta para la reunión | Opciones |
|---|---|
| ¿Qué es el "τ cinético"? | el transporte, $\tau_{trans}$ (regla en serie), u otro canal de reacción (regla en paralelo) |
| ¿Dónde entra la frecuencia efectiva? | solo en el flujo másico (mi propuesta) o también en $Q_p$ |
| ¿Integral de memoria o forma compacta? | la primera conserva la masa (80 µg, retrasada); la segunda da de 2 a 73 µg de gas y exige explicar el resto |
| ¿Qué significa la integral de 0 a τ? | ventana de memoria con núcleo exponencial (Duhamel) o promedio con límite fijo |
| ¿Qué es $y(x,t)$? | los volátiles disueltos $\rho_v$, la temperatura o la masa ablacionada |
| ¿Qué hacer con $\rho_v/\rho_a > 1$? | saturación y vía de burbujas en paralelo, o un límite de validez del modelo |

La separación de variables y la integral de memoria son el núcleo matemático del acople: transforman la capa 2 de la sección 3 en una sola ecuación ordinaria para $\Theta(t)$, alimentada por la temperatura superficial que entrega la capa 1. Todo lo que el modelo no sabe del material queda concentrado en dos tiempos, $\tau_{quim}$ y $\tau_{trans}$, y en la regla con que se combinan.

[Ver simulación del acople](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/acople_tau.ipynb)

> **Síntesis de la sección 4:** La forma separable $X(x)~\Theta(t)$ sale de linealizar Arrhenius en la piel de reacción, con un espesor efectivo de unos 11 nm. La parte temporal es una integral de memoria que recupera a Wu cuando el transporte es rápido y produce ablación tardía cuando es lento. Los tiempos de pasos sucesivos se suman en serie, $k_{ef} = k/(1+Da)$, y las vías alternativas, en paralelo. La forma compacta en serie no conserva la masa por sí sola y la integral de memoria sí; aplicada a la secuencia generación y salida, la regla en paralelo multiplica la masa por pulso hasta por 135.
>
> **Vacío que cierra:** Propone la forma matemática de la capa 2 para "Liberación inmediata del monómero" (S0.8 y S6.2) y "Retardo de ablación" (S7.5), ambos de tipo C, y conecta "Emisión de partículas" (S0.10) con la vía de burbujas. Queda pendiente de la discusión con el profesor Coral.

## 5. Validación

Con el APPT de Pisa (Agüero et al., 2025): reemplazar su ablación electromagnética (ṁ ∝ μ₀I²/U_crit) por el modelo de la capa 2 y
comparar con la masa por pulso medida (~22 µg) y con V(t) e I(t). Los datos de Pisa no se suben al repositorio sin autorización.

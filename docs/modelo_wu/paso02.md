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


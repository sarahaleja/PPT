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

El PTFE real es semicristalino (cristalinidad de 0.59 a 0.63, con zonas amorfas y poros). El modelo usa propiedades promedio y no distingue esas fases. Para la ablación por arco, donde el calor entra por la superficie, es una simplificación aceptable. Pesaría más en ablación láser, donde la microestructura decide dónde se deposita la energía.

**S0.5 · Fusión nítida**

La fusión real del PTFE ocurre en un intervalo de unos 20 K alrededor de 600 K, y además hay transiciones cristalinas a 292 y 303 K que el modelo ignora. Su efecto sobre la ablación es pequeño, porque la superficie supera los 1000 K.

**S0.6 · Datos descriptivos que no entran en las ecuaciones**

- **C–F = 466 kJ/mol:** mi cálculo por la ley de Hess con C₂F₆ da 530.5 ± 5.7 kJ/mol. Wu no indica de dónde sale su valor. No afecta el modelo porque ninguna ecuación lo usa.
- **Viscosidad de 10¹¹–10¹² Pa·s:** otras fuentes dan del orden de 10¹⁰ Pa·s en la fusión. Tampoco entra en las ecuaciones.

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

Suponer que el C₂F₄ sale apenas se forma equivale a decir que su transporte hacia la superficie es instantáneo. En mi notación, el número de Damköhler es nulo: $Da = \tau_{trans}/\tau_{quim} \to 0$. Wu no lo plantea como supuesto, aunque decide cuánta masa sale y cuándo. Lo evalúo en el Paso 6 (flujo másico y recesión, Ecs. 2.14–2.15).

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

La corrección no-Fourier depende de la longitud $\sqrt{a \tau_0}$. Con $a \approx 10^{-7}$ m²/s y $\tau_0 \approx 10^{-12}$ s, esa longitud es de unos 0.3 nm, mientras que la capa calentada en un pulso de arco mide de 0.3 a 1 µm. Para la ablación por arco, Fourier es adecuada. En el capítulo 3 los autores sí usan conducción no-Fourier para pulsos láser.


> **Resultado del paso 0:** modelo 1D de una cara promedio, PTFE homogéneo con fusión nítida en 600 K, tres etapas, masa que sale solo como monómero liberado de inmediato, fuente de calor impuesta desde el circuito y conducción de Fourier. Estado global: Ambiguo, por tres supuestos implícitos que reviso más adelante (S0.1, S0.8 y S0.11).
>
> **Con este resultado →** sé qué zonas tiene el dominio y qué fenómenos entran. El siguiente paso es revisar las propiedades del PTFE que alimentan todas las ecuaciones (Tabla 2.1).

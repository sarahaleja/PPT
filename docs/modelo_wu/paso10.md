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


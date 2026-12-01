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


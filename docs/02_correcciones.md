# Correcciones al modelo de Wu et al. (2025), capítulo 2

Cada corrección corresponde a una fila con estado Error, o a una fila Ambigua para la que propongo un ajuste, en
[`01_modelo_wu.md`](01_modelo_wu.md). En cada una indico qué plantea Wu, por qué está mal y
cuál es la forma corregida.

---

<a id="c1"></a>

## C1 — Densidad de referencia (corrección propuesta)

**Viene de:** Paso 1, fila "Densidad de referencia" (Tabla 2.1 y Ec. 2.14).

### Dos valores para la misma densidad

#### Planteamiento de Wu

La Tabla 2.1 da dos densidades para el PTFE sólido a 298 K:

| Fuente en la tabla | Valor a 298 K |
|---|---|
| $\rho_{ref}$, "densidad de referencia a $T_c$ = 298 K" | 1933 kg/m³ |
| $\rho_c(T)$ evaluada en 298 K | 2168 kg/m³ |

La velocidad de recesión usa la primera (Ec. 2.14):

$$v = -\frac{\dot m}{\rho_{ref}}$$

#### Corrección

La recesión convierte masa ablacionada en longitud de barra consumida. Esa longitud se mide sobre el sólido sin calentar, así que la densidad que corresponde es la del sólido a la temperatura inicial $T_0$ = 298 K, que la propia tabla da como $\rho_c(T_0)$:

$$v = -\frac{\dot m}{\rho_c(T_0)}, \qquad \rho_c(298\ \text{K}) = 2168\ \text{kg/m}^3$$

Es la misma definición que da el modelo del que Wu parte (Gatsonis et al., 2007, p. 7): la densidad de referencia es la del PTFE inicial, antes de calentarse, y se usa en lugar de la densidad de la superficie porque esta daría velocidades de recesión erróneas cuando se desprecia la dilatación térmica.

Así el modelo usa una sola densidad para el sólido.

*Alcance.* La corrección solo cambia la velocidad de recesión y el retroceso de la superficie; la masa ablacionada por pulso no cambia, porque se calcula con la densidad del fundido (Ec. 2.15). Queda como propuesta mientras no se conozca de dónde sale el valor de 1933 kg/m³, que Wu usa igual en los capítulos 3 y 5. Con la corrección, la recesión calculada baja un 11 % respecto a la de Wu (1933/2168 = 0.89).

> **Resultado de C1:** propongo reemplazar $\rho_{ref}$ por $\rho_c(T_0)$ = 2168 kg/m³.
>
> **Con este resultado →** la recesión del Paso 6 (flujo másico y recesión, Ecs. 2.14–2.15) se calcula con la densidad corregida.


---

<a id="c2"></a>

## C2 — Flujo de calor a la superficie (corrección propuesta)

**Viene de:** Paso 2, fila "Flujo de calor a la superficie" (p. 30, Fig. 2.8).

### Energía que recibe la superficie

#### Planteamiento de Wu

$$I_0 = \frac{0.05~V(t)~I(t)}{A_g}$$

$V(t)$ no está definido. La Fig. 2.8 se reproduce con el voltaje del condensador y el valor absoluto, $I_0 = 0.05~|V_C I|/A_g$. Con esa lectura la superficie recibe 1.23 J de los 13.5 J almacenados: el 9.1 %, no el 5 % que Wu declara, porque el valor absoluto cuenta como energía del arco la que vuelve al condensador.

#### Corrección

Para que la superficie reciba el 5 % de la energía que se disipa en la descarga, el flujo tiene que construirse con la potencia disipada, que en el RLC es la de la resistencia:

$$I_0(t) = \frac{0.05~I(t)^2 R_{eq}}{A_g}$$

| Lectura | Energía a la superficie | Fracción de $E_0$ |
|---|---|---|
| $0.05~\lvert V_C I\rvert/A_g$ (Wu, reconstruida) | 1.23 J | 9.1 % |
| $0.05~\max(V_C I, 0)/A_g$ (anular los tramos negativos) | 0.95 J | 7.0 % |
| $0.05~I^2 R_{eq}/A_g$ (propuesta) | 0.675 J | 5.0 % |

Con la corrección el máximo del flujo baja a 5.7×10⁸ W/m² y ocurre en el máximo de corriente (1.1 µs), en lugar de 1.14×10⁹ W/m² a 0.61 µs.

*Alcance.* La corrección hace consistente el balance de energía con el 5 % que el propio Wu declara, pero no resuelve qué fracción de la energía llega realmente a la superficie: ese 5 % sigue siendo un dato de otro propulsor (Alexeev et al., 2003). Queda como propuesta mientras no se confirme qué voltaje usaron los autores.

> **Resultado de C2:** propongo $I_0 = 0.05~I^2 R_{eq}/A_g$, que entrega a la superficie exactamente el 5 % de la energía disipada.
>
> **Con este resultado →** la etapa de calentamiento (Paso 3, Ecs. 2.1–2.5) y la de cambio de fase (Paso 4, Ecs. 2.6–2.10) se pueden calcular con un flujo de calor consistente con su propia fracción de energía.

---

## Referencias

- Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2. Springer. https://doi.org/10.1007/978-981-97-7958-1_2 (CC BY 4.0).
- Alexeev, Yu. A., Kazeev, M. N. y Kozlov, V. F. (2003). Propellant energy flux measurements in pulsed plasma thruster. IEPC-2003-0039.
- Gatsonis, N. A., Juric, D., Stechmann, D. P. y Byrne, L. (2007). Numerical analysis of Teflon ablation in pulsed plasma thrusters. AIAA 2007-5227.

# Física del material: el PTFE como sistema físico

Bloque invariante del material: las propiedades y los tiempos característicos que salen de la estructura del PTFE y no dependen
del mecanismo del propulsor (arco o láser). La fuente de calor solo decide qué región de este mapa recorre el proceso.

*Documento en construcción. Los valores vienen de mi bloque de cálculos (auditoría de cálculos 01 a 08) y del marco teórico;
cada uno se completará con su estado epistémico.*

## 1. Estabilidad molecular

| Magnitud | Valor | Origen |
|---|---|---|
| Disociación C–C ($D^\circ_{CC}$) | 409.2 ± 17.3 kJ/mol | ley de Hess con C₂F₆ (Giannetti, 2005) |
| Disociación C–F ($D^\circ_{CF}$) | 530.5 ± 5.7 kJ/mol | ley de Hess con C₂F₆ |
| Energía de activación de la pirólisis | 347.3 kJ/mol | Siegle et al. (1964); Madorsky et al. (1953): A = 4.7×10¹⁸ s⁻¹, B_p = 40 511 K |
| Relación con $H_p$ | $H_p \approx D^\circ_{CC} - D_\pi$, con $D_\pi \approx$ 240 kJ/mol | inferencia propia |

## 2. Estructura cristalina y densidad

| Magnitud | Valor | Origen |
|---|---|---|
| Densidad del cristal, forma IV | 2302 kg/m³ | geometría helicoidal 15/7 (Clark, 1999) |
| Densidad del cristal, forma II | 2344 kg/m³ | Clark (1999) |
| PTFE sinterizado | 2168.9 kg/m³ | Rae y Brown (2016) |
| Cristalinidad $X_c$ | 0.59 a 0.63 | por densidad |

## 3. Respuesta acústica y térmica

| Magnitud | Valor |
|---|---|
| Velocidades del sonido del sólido | $C_L$ = 1312 ± 5 m/s, $C_T$ = 518 ± 1 m/s |
| Difusividad | 1.09×10⁻⁷ m²/s (sólido), 1.06×10⁻⁷ m²/s (fundido) |
| Tiempo de relajación térmica $\tau_0$ | 7.5×10⁻¹³ s (sólido), 1.8×10⁻¹² s (fundido) |

## 4. Relojes del material

| Reloj | Expresión | Qué mide |
|---|---|---|
| $\tau_0$ | relación de Chester | relajación del flujo de calor; longitud $\sqrt{a\tau_0}$ ≈ 0.3 nm: Fourier basta para el arco |
| $\tau_{quim}(T)$ | $1/(A_p e^{-B_p/T})$ | generación de monómero |
| $\tau_{th}(L)$ | $L^2/a$ | difusión del calor |
| $\tau_{trans}(L)$ | $L^2/D_v$ | salida del monómero; **falta $D_v$** |
| $\tau_{ac}(L)$ | $L/C_L$ | confinamiento de esfuerzos |
| $\tau_{visc}$ | $\eta/G$ | si el fundido fluye o se fractura (número de Deborah) |

## 5. Número de Damköhler en la piel de reacción

Con la piel de reacción $\delta_r = T_s^2/(B_p G)$ y el balance de energía de la ablación, la velocidad se cancela:

$$Da = \frac{\tau_{trans}}{\tau_{quim}} \approx \frac{\lambda T_s^2}{B_p \rho_0 Q^* D_v} = \underbrace{\frac{a}{D_v}}_{Le} \cdot \underbrace{\frac{c_p T_s^2/B_p}{Q^*}}_{\varepsilon \approx 0.02-0.04}$$

Da no depende de la intensidad de la fuente (solo débilmente, a través de $T_s$). El umbral es $D_v \approx$ 2×10⁻⁹ m²/s: por encima,
control químico; por debajo, el monómero se acumula. El mismo ε da la validez de la piel delgada, $\delta_r/\delta_{th} = \varepsilon$.

## Pendiente

- Coeficiente de difusión $D_v(T)$ del C₂F₄ en PTFE fundido, con su estado epistémico.
- Rango de validez de las propiedades del fundido.

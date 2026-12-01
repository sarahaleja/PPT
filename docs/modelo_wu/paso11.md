## Paso 11: Resultados

**Objetivo:** contrastar los resultados de Wu et al. con las observaciones de los pasos anteriores y con mi reproducción del modelo, y evaluar las conclusiones sobre la influencia de la inductancia.

**Referencia en el modelo original:** sección 2.3, Figs. 2.8 a 2.14 y Tabla 2.1 (pp. 31 a 37).

Las simulaciones de este paso son mi reproducción del modelo con el simulador de las tres etapas descrito en el Paso 4 (cambio de fase, Ecs. 2.6 a 2.10), con las ecuaciones de Wu et al. tal como están impresas y, para comparar, con la Ec. 2.11 corregida (C6).

![Influencia de la inductancia: Figs. 2.13 y 2.14 frente a mis simulaciones](../animaciones/paso11_inductancia.svg)

### Proceso básico de ablación

#### Formulación original

Con los parámetros de la Tabla 2.1, la superficie alcanza 600 K "after a relaxation time of approximately 0.5 μs", su temperatura máxima es de "1439 K at 0.84 μs", el flujo másico máximo ocurre a 0.86 µs y "the ablated mass of the propellant accounts for more than 95% of the total ablated mass" durante el primer ciclo de la densidad de flujo (p. 31). A 15 µs quedan unas 1.6 µm de fundido (p. 33).

*Función en el modelo.* Es el caso de referencia con que los autores describen el proceso de ablación.

#### Evaluación

**Clasificación: Pendiente de verificación**

**S11.1 · Contraste de los resultados con los pasos anteriores (pendiente de verificación)**

| Resultado | Wu et al. | Mi reproducción | Observación |
|---|---|---|---|
| tiempo hasta 600 K | ~0.5 µs | 0.26 µs con $R_r$ = 0 | requiere $R_r \approx$ 0.6 (S3.9) |
| $T_s$ máxima | 1439 K | 1368 a 1491 K | depende de la malla; 1437 K con celdas de 20 nm (S9.3) |
| flujo másico máximo | ~185 kg/(m²·s) | 156 a 200 kg/(m²·s) | requiere el término convectivo de la Ec. 2.10 (S4.10) |
| espesor fundido máximo | ~2.15 µm | 1.59 µm impreso; 0.58 µm con C6 | término de flujo en la interfaz (S5.3 y S5.4) |
| fundido a 15 µs | ~1.6 µm | 1.38 µm impreso; 0 con C6 | ídem |
| masa por pulso | ~37 µg (inferida) | 80 a 152 µg | depende de $R_r$ y de la densidad de flujo (S6.6) |
| masa en el primer ciclo | más del 95 % | 58 a 74 % | pendiente |

Las lecturas de las Figs. 2.8 a 2.10 son visuales. Con las ecuaciones tal como están impresas, mi reproducción da el orden de magnitud de todos los resultados de los autores; las diferencias se concentran en las magnitudes que dependen de datos no reportados ($R_r$, $C_s$, la malla). Con la Ec. 2.11 corregida, el espesor fundido y su persistencia se reducen por un factor de 3 a 4.

### Influencia de la inductancia

#### Formulación original

"Keeping other calculation parameters unchanged, the equivalent inductance values of the external circuit are set to 4, 24, and 44 nH" (p. 34). Los autores concluyen que al disminuir la inductancia "the damping of the discharge circuit increases, the peak heat flux increases, the oscillation decreases, and the energy is released rapidly" (p. 34), y que con baja inductancia "there is a large amount of ablated propellant, while the thickness of the molten propellant is small" (p. 36).

*Función en el modelo.* Sustenta la recomendación de reducir la inductancia para mejorar la utilización del propelente.

#### Evaluación

**Clasificación: Consistencia física; información insuficiente**

**S11.2 · Inductancia externa o total (información insuficiente)**

El texto llama a los valores "inductance values of the external circuit", pero la Tabla 2.1 da una inductancia equivalente total de 51.33 nH, que no figura entre ellos. Calculé el máximo de la densidad de flujo con las dos lecturas:

| $L$ en el circuito | $\zeta$ | Máximo de $0.05~\lvert V_C I\rvert/A_g$ |
|---|---|---|
| 4 nH (total) | 0.69 | 3.1×10⁹ W/m² |
| 24 nH (total) | 0.28 | 1.6×10⁹ W/m² |
| 44 nH (total) | 0.21 | 1.2×10⁹ W/m² |
| 4 + 7.33 nH | 0.41 | 2.2×10⁹ W/m² |

La Fig. 2.11 muestra máximos de unos 3.0×10⁹, 1.7×10⁹ y 1.35×10⁹ W/m² (lectura visual), compatibles con la primera lectura: los valores son inductancias totales y el caso de referencia de 51.33 nH no forma parte del estudio.

**S11.3 · Tendencias con la inductancia (consistencia física)**

El amortiguamiento relativo $\zeta = (R/2)\sqrt{C/L}$ crece al disminuir $L$, y el máximo de corriente aumenta, como afirman los autores. Simulé los tres casos con las ecuaciones impresas:

| $L$ | Flujo másico máximo, Fig. 2.13 | Mi reproducción | Espesor máximo, Fig. 2.14 | Mi reproducción | Fin del fundido, Fig. 2.14 | Mi reproducción |
|---|---|---|---|---|---|---|
| 4 nH | ~1250 kg/(m²·s) | 585 kg/(m²·s) | ~1.3 µm | 1.06 µm | ~12 µs | 7.5 µs |
| 24 nH | ~460 kg/(m²·s) | 290 kg/(m²·s) | ~1.65 µm | 1.24 µm | ~22 µs | 19.4 µs |
| 44 nH | ~300 kg/(m²·s) | 217 kg/(m²·s) | ~1.85 µm | 1.52 µm | ~29 µs | 31.9 µs |

Las lecturas de las Figs. 2.13 y 2.14 son visuales. Mi reproducción sigue las mismas tendencias: menor inductancia, mayor flujo másico máximo, menor espesor fundido y resolidificación más temprana. El flujo másico máximo de los autores es más sensible a la inductancia que el mío, lo que es compatible con la dependencia de la temperatura superficial respecto de la malla (S9.3).

**S11.4 · Masa total frente a flujo másico máximo (pendiente de verificación)**

Los autores no reportan la masa ablacionada por pulso para ningún caso; la afirmación de que la baja inductancia produce "a large amount of ablated propellant" se apoya en el flujo másico máximo. Integrado en el tiempo, el flujo másico de mi reproducción da 109, 120 y 143 µg para 4, 24 y 44 nH con las ecuaciones impresas, y 86, 71 y 77 µg con la Ec. 2.11 corregida: el pulso es más intenso pero más corto, y la masa total no aumenta al reducir la inductancia. La reducción del espesor fundido sí es robusta: de 1.52 a 1.06 µm con las ecuaciones impresas y de 0.54 a 0.22 µm con C6.

*Implicaciones sobre el modelo.* La recomendación de reducir la inductancia se sostiene por la menor capa fundida, asociada en el texto a la emisión de partículas, que el modelo no representa (S0.10 y S7.5), y no por una mayor masa ablacionada. La masa por pulso, que es la magnitud comparable con el propulsor, debería reportarse.

Vacío: tipo B (S11.2); tipo C (S11.4, emisión de partículas)

[Ver simulación del Paso 11](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso11_resultados.ipynb)

> **Síntesis del paso 11:** con las ecuaciones tal como están impresas, mi reproducción alcanza el orden de magnitud de todos los resultados de Wu et al. y las mismas tendencias con la inductancia, que son inductancias totales y no externas. Las diferencias se concentran en magnitudes que dependen de datos no reportados. El espesor fundido, base de las conclusiones sobre la ablación tardía, se reduce por un factor de 3 a 4 con la condición de Stefan corregida, y la masa total por pulso no aumenta al reducir la inductancia, aunque sí lo haga el flujo másico máximo.
>
> **Implicación para el paso siguiente:** no hay un paso siguiente en el capítulo y la auditoría queda completa. Los vacíos de tipo A se cierran con las correcciones C1 a C10, los de tipo B con el bloque del material y los de tipo C, la liberación de volátiles, la ablación tardía y la emisión de partículas, con el modelo de tiempos característicos (`04_acople.md`).

---


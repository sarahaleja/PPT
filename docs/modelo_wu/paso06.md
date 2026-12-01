## Paso 6: Ablación y recesión

**Objetivo:** analizar cómo el modelo convierte la reacción de despolimerización en pérdida de masa y en desplazamiento de la superficie.

**Referencia en el modelo original:** sección 2.1.2, Ec. 2.14, Ec. 2.15 y expresión de la recesión (p. 26); resultados en las Figs. 2.8 y 2.10 (pp. 33 y 34). Emplea los parámetros cinéticos y la densidad de referencia (Paso 1) y el campo de temperatura del fundido (Paso 4, cambio de fase, Ecs. 2.6 a 2.10).

El flujo másico es la integral, sobre la capa fundida, de la masa que reacciona por unidad de volumen y de tiempo; la recesión es esa masa expresada como espesor de propelente consumido. Las dos expresiones son el punto en que la descripción térmica se convierte en la magnitud que interesa al propulsor, la masa por pulso. La representación siguiente compara la masa y la recesión que se infieren de las figuras de Wu et al. con las de mis simulaciones:

![Masa ablacionada y recesión: lecturas de las Figs. 2.8 y 2.10 frente a mis simulaciones](../animaciones/paso6_masa.svg)

### Flujo másico

#### Formulación original

$$\dot m = A_p \int_{s_m}^{s} \rho_a~\exp\left(-B_p/T_a\right) dx \qquad \text{(Ec. 2.15)}$$

*Función en el modelo.* Determina la masa ablacionada por unidad de área y de tiempo, que interviene en la recesión (Ec. 2.14) y en el término convectivo de la superficie (Ec. 2.10).

#### Evaluación

**Clasificación: Consistencia; supuesto implícito**

**S6.1 · Coherencia con el sumidero de energía (consistencia matemática)**

El integrando tiene unidades de s⁻¹ · kg/m³ y la integral sobre la longitud da kg/(m²·s). La tasa local de reacción, $A_p \rho_a e^{-B_p/T_a}$, es la misma que multiplica a $H_p$ en la Ec. 2.8; por lo tanto, la energía química retirada del fundido es exactamente la que corresponde a la masa ablacionada:

$$\int_{s_m}^{s} Q_p~dx = -\int_{s_m}^{s} H_p(T_a)~A_p \rho_a~e^{-B_p/T_a}~dx$$

**S6.2 · Liberación inmediata de la masa que reacciona (supuesto implícito)**

La Ec. 2.15 cuenta como ablacionada toda la masa que se despolimeriza, en el instante en que se despolimeriza y en cualquier profundidad del fundido. Supone, por lo tanto, que el monómero abandona el material sin demora, el mismo supuesto de S0.8: el transporte del monómero desde su punto de formación hasta la superficie no tiene escala de tiempo propia. Con la cinética de la Tabla 2.1 la reacción se concentra en algunos nanómetros junto a la superficie (S4.6), de modo que el supuesto es menos restrictivo de lo que parece; su validez depende, sin embargo, de una comparación entre el tiempo de reacción y el de transporte que el modelo no contiene.

**S6.3 · Resolución numérica de la capa de reacción (consistencia numérica)**

Comprobé la sensibilidad del flujo másico máximo al tamaño de celda: 460 kg/(m²·s) con celdas de 8 y de 4 nm sin el término convectivo, y 156 y 154 kg/(m²·s) con celdas de 8 y de 2 nm con él. En mi formulación, el máximo del flujo másico está convergido a escala de pocos nanómetros; los requisitos de malla de la formulación de Wu et al. se examinan en el Paso 9 (malla, Ec. 2.22).

Vacío: tipo C (S6.2)

### Velocidad de recesión y masa por pulso

#### Formulación original

$$v = -\frac{\dot m}{\rho_{ref}} \qquad \text{(Ec. 2.14)}$$

donde $\rho_{ref}$ = 1933 kg/m³ es "the reference density of PTFE (Tc = 298 K)" (p. 26), y la recesión acumulada es $\Delta s = \int v~dt$. Wu et al. no reportan la masa ablacionada por pulso; afirman que en el primer ciclo de la densidad de flujo "the ablated mass of the propellant accounts for more than 95% of the total ablated mass" (p. 31).

*Función en el modelo.* Desplaza la superficie expuesta y cuantifica el propelente consumido.

#### Evaluación

**Clasificación: Consistencia, condicionada a C1**

**S6.4 · Signo y significado de la recesión (consistencia)**

Con $x$ medido desde la cola, el signo negativo desplaza la superficie hacia la cola, como corresponde. Dividir por la densidad del sólido frío expresa la recesión como espesor de propelente original consumido, aunque la masa abandone el material desde el fundido, cuya densidad es menor: es una elección coherente con una coordenada referida al material sin deformar, lo que es una inferencia mía. Con esa interpretación, la densidad adecuada es la del sólido a 298 K, $\rho_c(298)$ = 2168 kg/m³, y no 1933 kg/m³ (S1.5 y C1); la diferencia reduce la recesión en un 11 %.

**S6.5 · Coherencia entre las Figs. 2.8 y 2.10 (consistencia)**

*Paso 1.* El pulso de flujo másico de la Fig. 2.8 tiene un máximo de unos 185 kg/(m²·s) y un ancho de unos 0.3 µs (lectura visual), de modo que la masa por unidad de área es aproximadamente

$$\int \dot m~dt \approx (185)(0.3\times10^{-6}) = 5.6\times10^{-5}~\text{kg/m}^2$$

*Paso 2.* Con la Ec. 2.14 y $\rho_{ref}$ = 1933 kg/m³, la recesión correspondiente es

$$\Delta s \approx \frac{5.6\times10^{-5}}{1933} = 0.029~\mu\text{m}$$

*Paso 3.* La superficie de la Fig. 2.10 se estabiliza a unos 0.03 µm por debajo de su posición inicial (lectura visual). Las dos figuras son coherentes entre sí. Sobre el área expuesta de 6.75 cm², la masa por pulso que se infiere de ellas es de unos 37 µg.

**S6.6 · Masa por pulso en mis simulaciones (pendiente de verificación)**

Las simulaciones de esta fila son mi reproducción numérica del modelo de Wu et al. con el simulador de las tres etapas descrito en el Paso 4 (cambio de fase, Ecs. 2.6 a 2.10): propiedades de la Tabla 2.1, densidad de flujo $0.05~\lvert V_C I\rvert/A_g$, $R_r$ = 0, $T_0$ = 300 K y el término convectivo de la Ec. 2.10 con $C_s = C_a(T_s)$. No incorporan ningún dato ajeno al texto. Las dos variantes difieren solo en la condición de Stefan: una usa la Ec. 2.11 corregida (C6) y la otra la Ec. 2.11 tal como está impresa, que es la que mejor reproduce las Figs. 2.9 y 2.10 (S5.4).

| Variante | Masa por unidad de área | Masa por pulso | Recesión con 1933 kg/m³ | Fracción en el primer ciclo |
|---|---|---|---|---|
| Figs. 2.8 y 2.10 (lectura visual) | 5.6×10⁻⁵ kg/m² | ~37 µg | ~0.03 µm | más del 95 % (texto) |
| ecuaciones de Wu con la Ec. 2.11 corregida (C6) | 1.2×10⁻⁴ kg/m² | 80 µg | 0.062 µm | 74 % |
| ecuaciones de Wu tal como están impresas | 2.2×10⁻⁴ kg/m² | 152 µg | 0.116 µm | 58 % |

Mis simulaciones producen entre 2 y 4 veces la masa que se infiere de las figuras, y una fracción menor en el primer ciclo, que termina a 1.41 µs: la masa sigue reaccionando mientras la superficie se enfría después del primer máximo. El pulso de la Fig. 2.8 es más estrecho que el mío, lo que es compatible con un calentamiento menos intenso; un coeficiente de reflexión no nulo (S1.6) o la lectura de la densidad de flujo propuesta en C2 reducirían la masa. Sin $R_r$ la diferencia no puede atribuirse.

*Implicaciones sobre el modelo.* La masa por pulso, la única magnitud del modelo comparable directamente con un propulsor, depende de dos datos que el texto no fija: $R_r$ y la definición de la densidad de flujo. Las formas de las Ecs. 2.14 y 2.15 son correctas.

Vacío: tipo B (S6.4 y S6.6)

[Ver corrección C1](02_correcciones.md#c1)

[Ver simulación del Paso 6](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/paso6_ablacion.ipynb)

> **Síntesis del paso 6:** el flujo másico (Ec. 2.15) y la velocidad de recesión (Ec. 2.14) son consistentes entre sí, con el sumidero de energía de la Ec. 2.8 y con las Figs. 2.8 y 2.10, cuya masa inferida es de unos 37 µg por pulso. La Ec. 2.15 supone que toda la masa que reacciona se libera en el acto (S6.2), y la recesión usa una densidad de referencia que no es la del sólido frío (C1). Mis simulaciones dan entre 2 y 4 veces esa masa, una diferencia que no puede atribuirse sin $R_r$.
>
> **Implicación para el paso siguiente:** con la pérdida de masa formulada, el paso siguiente examina qué ocurre cuando termina la descarga: el enfriamiento del material y la ablación que los autores atribuyen a esa etapa (Ecs. 2.16 a 2.20).

---


# Estado de la investigación

Solo estado y resumen de resultados por paso; las razones van en `decisiones.md`, las verificaciones en `validaciones.md`.

## Estado

| Paso | Tema | Estado |
|---|---|---|
| 0 | Escenario y supuestos globales | Ambiguo |
| 1 | Propiedades (Tabla 2.1) | Ambiguo (C1 propuesta) |
| 2 | Fuente de calor | Ambiguo (C2 propuesta) |
| 3 | Calentamiento sin fusión (Ecs. 2.1–2.5) | Error (C3, C4) |
| 4 | Cambio de fase (Ecs. 2.6–2.10) | Error (C5) |
| 5 | Frente de fusión (Ecs. 2.11–2.13) | Error (C6, C7) |
| 6 | Ablación y recesión (Ecs. 2.14–2.15) | Consistente (C1; S6.2 tipo C) |
| 7 | Enfriamiento natural (Ecs. 2.16–2.20) | Ambiguo (C8; S7.5 tipo C) |
| 8 | Transformación de coordenadas (Ecs. 2.21, 2.23–2.26) | Error (C9) |
| 9 | Malla (Ec. 2.22) | Ambiguo (C10 propuesta) |
| 10 | Validación (Ecs. 2.27–2.29) | Consistente, alcance limitado |
| 11 | Resultados (Figs. 2.8–2.14) | Reproducido en orden de magnitud |

C1 densidad de referencia (ρ_ref = 1933 frente a ρ_c(298) = 2168; solo afecta la recesión). C2 flujo: la Fig. 2.8 corresponde a
0.05|V_C I|/A_g, que entrega 9.1 % de E0 = 13.5 J; propuesta 0.05 I²R_eq/A_g (5 %). C3 convención de signos (x desde la cola;
calor que entra +k ∂T/∂x). C4 energía del arco contada dos veces (superficie + volumen; 5.4 % en 1 cm). C5 Ec. 2.6 sin signo igual; Ec. 2.10 con signo C3,
forma ṁ C_a(T_s) T_s (la Fig. 2.3 da W/m³); el término retira el 17 % de la energía y lleva T_s máx 1527 → 1470 K y ṁ máx 460 → 156
(Wu: 1439 K, ~185). C6 Stefan sin (1−R_r)I(s_m): con él el material recibe 195 % y el fundido llega a 1.59 µm (Wu 2.15), sin él 0.58 µm.
C7 s_m = s(t0) − ∫v_m dt. Paso 6: Figs. 2.8 y 2.10 coherentes (~37 µg, Δs ≈ 0.03 µm); mis simulaciones 80 a 152 µg.
C8 notación única en el enfriamiento (Q_m = Q_p; la Ec. 2.18 usa C_m: respalda C_a en C5). S7.5: τ(700 K) = 2.6e6 s, sin ablación tardía.
C9 Ec. 2.26 con 1/(s−θ)², Q = Q_p; transformación indefinida si s − θ = 0. C10 malla: T_s máx 1368 (80 nm), 1437 (20 nm, = Wu),
1483 (4 nm); ṁ y espesor estables (<10 %). Simulador: `simulaciones/ablacion_wu.py` (celdas de 8 nm, ~90 s por 50 µs con numba).


## Auditoría del capítulo 2: completa

Pasos 0 a 11 escritos. P10: 2.27 correcta (ΔT_s = 195 K); propiedades de validación ≠ Tabla 2.1; sin fusión ni fronteras móviles;
Kemp con raíz correcta; Δh de la Fig. 2.7 ≈ 2e4–6e4 J/kg (≪ H_p); a/v² ≈ 4–17 µs ≫ 0.3 µs. P11: L = 4, 24, 44 nH son totales;
tendencias reproducidas; masa por pulso no crece al bajar L (109, 120, 143 µg). Siguiente: `docs/03_fisica_material.md` y `docs/04_acople.md`.
No verifiqué la relación con los escenarios de Gatsonis et al. (2007).

## Física del material (`docs/03_fisica_material.md`): primera versión completa

Rama `fisica-material`. Secciones: estabilidad molecular (D_CC 409.2, D_CF 530.5 kJ/mol por Hess con C₂F₆), estructura y densidad
(ρ_c IV = 2302, sinterizado 2168.9 medido: cierra S1.5), propiedades térmicas (a_a de 1.6e-8 a 1.14e-7 m²/s: cierre parcial de S1.1),
relojes (τ0 sólido 1.90e-13 s; fundido 7.6e-13 s estimado, entre 1e-13 y 2e-12: Fourier basta; S7.5 reducido a volátiles atrapados),
Da = (a_a/D_v) ε con ε = 0.029 (umbral D_v* ≈ 0.4 a 1e-9 m²/s, cierra el criterio de S6.2) y mapa de regímenes. Pendiente crítico: P-5.

## Acople (`docs/04_acople.md`): sección 4 en borrador para discusión

Rama `acople-tau`. Separación de variables en la piel, integral de memoria (Duhamel), camino en serie y en paralelo, comparación
numérica (V-7): en serie la masa (80.3 µg) se retrasa y con D_v = 1e-11 quedan 31 µg atrapados; la forma compacta A/(1+Da) libera
de 2 a 73 µg de gas sin conservar la masa; en paralelo la masa llega a 1160 µg con D_v = 1e-9 (no física para pasos sucesivos).
Página nueva `paginas/acople.html`. Pendiente: decisiones de la reunión con Coral (D-6) y P-6.
Animación interactiva del acople (`animaciones/acople_flujo.html`, generada por `generar_acople.py` con los datos de `acople_tau.csv`):
camino y D_v seleccionables, control de tiempo, piel de reacción, monómero disuelto y gas. Botones de Colab en `03` (secciones 1, 2,
4 y 5) y en `04` (sección 4).

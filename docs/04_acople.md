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

## 4. Validación

Con el APPT de Pisa (Agüero et al., 2025): reemplazar su ablación electromagnética (ṁ ∝ μ₀I²/U_crit) por el modelo de la capa 2 y
comparar con la masa por pulso medida (~22 µg) y con V(t) e I(t). Los datos de Pisa no se suben al repositorio sin autorización.

# Índice científico (generado por `scripts/indice.py`; no editar a mano)

Leer por rango: `sed -n 'A,Bp' archivo` o Read con offset. Las líneas son las del archivo indicado.

## Secciones

| Archivo | Línea | Líneas | Título |
|---|---|---|---|
| `docs/modelo_wu/paso00.md` | 1 | 155 | Paso 0: Formulación del problema y supuestos globales |
| `docs/modelo_wu/paso01.md` | 1 | 256 | Paso 1: Propiedades del PTFE |
| `docs/modelo_wu/paso02.md` | 1 | 138 | Paso 2: Acoplamiento entre la descarga y la superficie |
| `docs/modelo_wu/paso03.md` | 1 | 237 | Paso 3: Calentamiento sin fusión |
| `docs/modelo_wu/paso04.md` | 1 | 191 | Paso 4: Cambio de fase |
| `docs/modelo_wu/paso05.md` | 1 | 175 | Paso 5: Frente de fusión |
| `docs/modelo_wu/paso06.md` | 1 | 94 | Paso 6: Ablación y recesión |
| `docs/modelo_wu/paso07.md` | 1 | 120 | Paso 7: Enfriamiento natural |
| `docs/modelo_wu/paso08.md` | 1 | 125 | Paso 8: Transformación de coordenadas |
| `docs/modelo_wu/paso09.md` | 1 | 88 | Paso 9: Malla |
| `docs/modelo_wu/paso10.md` | 1 | 126 | Paso 10: Validación del código |
| `docs/modelo_wu/paso11.md` | 1 | 89 | Paso 11: Resultados |
| `docs/modelo_wu/zz_referencias.md` | 1 | 9 | Referencias |
| `docs/correcciones/c01.md` | 1 | 40 | C1: Densidad de referencia (corrección propuesta) |
| `docs/correcciones/c02.md` | 1 | 37 | C2: Flujo de calor a la superficie (corrección propuesta) |
| `docs/correcciones/c03.md` | 1 | 34 | C3: Convención de signos del eje |
| `docs/correcciones/c04.md` | 1 | 31 | C4: Energía del arco contada dos veces |
| `docs/correcciones/c05.md` | 1 | 48 | C5: Interfaz y superficie fundida en la etapa de cambio de fase (corrección propuesta para el término convectivo) |
| `docs/correcciones/c06.md` | 1 | 36 | C6: Condición de Stefan sin el flujo del arco en la interfaz |
| `docs/correcciones/c07.md` | 1 | 30 | C7: Posición de la interfaz referida al inicio de la fusión |
| `docs/correcciones/c08.md` | 1 | 34 | C8: Notación y sumidero de la etapa de enfriamiento |
| `docs/correcciones/c09.md` | 1 | 30 | C9: Ecuación transformada del fundido |
| `docs/correcciones/c10.md` | 1 | 31 | C10: Orientación y resolución de la malla (corrección propuesta) |
| `docs/correcciones/zz_referencias.md` | 1 | 5 | Referencias |
| `docs/03_fisica_material.md` | 7 | 585 | 1. Estabilidad molecular |
| `docs/03_fisica_material.md` | 105 | 585 | 2. Conformación, estructura cristalina y densidad |
| `docs/03_fisica_material.md` | 202 | 585 | 3. Propiedades térmicas y mecánicas, y su rango de validez |
| `docs/03_fisica_material.md` | 270 | 585 | 4. Del enlace roto a la masa perdida: los relojes del material |
| `docs/03_fisica_material.md` | 409 | 585 | 5. Número de Damköhler en la piel de reacción |
| `docs/03_fisica_material.md` | 532 | 585 | 6. Mapa de regímenes |
| `docs/03_fisica_material.md` | 562 | 585 | Resumen de pendientes del bloque |
| `docs/03_fisica_material.md` | 576 | 585 | Referencias |
| `docs/04_acople.md` | 8 | 297 | 1. Tipos de vacío |
| `docs/04_acople.md` | 16 | 297 | 2. Vacíos identificados |
| `docs/04_acople.md` | 47 | 297 | 3. Arquitectura del modelo nuevo |
| `docs/04_acople.md` | 55 | 297 | 4. Acople por separación de variables: dos caminos para combinar los τ |
| `docs/04_acople.md` | 294 | 297 | 5. Validación |

## Observaciones

| Id | Ubicación | Clasificación | Vacío | Correcciones citadas | Título |
|---|---|---|---|---|---|
| S0.1 | `docs/modelo_wu/paso00.md:31` | supuesto implícito |  |  | Modelo unidimensional (supuesto implícito) |
| S0.2 | `docs/modelo_wu/paso00.md:35` | información insuficiente |  |  | Longitud de la barra (información insuficiente) |
| S0.3 | `docs/modelo_wu/paso00.md:39` | verificada en el Paso 3 |  |  | Convención del eje (verificada en el Paso 3) |
| S0.4 | `docs/modelo_wu/paso00.md:68` | limitación física |  |  | Medio homogéneo (limitación física) |
| S0.5 | `docs/modelo_wu/paso00.md:72` | limitación física |  |  | Fusión nítida (limitación física) |
| S0.6 | `docs/modelo_wu/paso00.md:76` | consistencia |  |  | Datos descriptivos (consistencia) |
| S0.7 | `docs/modelo_wu/paso00.md:100` | consistencia |  |  | Criterio de transición entre etapas (consistencia) |
| S0.8 | `docs/modelo_wu/paso00.md:118` | supuesto implícito |  |  | Liberación inmediata del monómero (supuesto implícito) |
| S0.9 | `docs/modelo_wu/paso00.md:122` | consistencia física |  |  | Temperatura de disociación y temperatura de fusión (consistencia física) |
| S0.10 | `docs/modelo_wu/paso00.md:126` | limitación física |  |  | Emisión de partículas (limitación física) |
| S0.11 | `docs/modelo_wu/paso00.md:142` | supuesto implícito |  |  | Acoplamiento unidireccional (supuesto implícito) |
| S0.12 | `docs/modelo_wu/paso00.md:146` | supuesto implícito |  |  | Ley de Fourier (supuesto implícito) |
| S1.1 | `docs/modelo_wu/paso01.md:55` | información insuficiente |  |  | Intervalo de validez no declarado (información insuficiente) |
| S1.2 | `docs/modelo_wu/paso01.md:70` | consistencia matemática |  |  | No linealidad de la conducción (consistencia matemática) |
| S1.3 | `docs/modelo_wu/paso01.md:88` | pendiente de verificación |  |  | Discontinuidades en la fusión (pendiente de verificación) |
| S1.4 | `docs/modelo_wu/paso01.md:100` | limitación física |  |  | Variación de la densidad del fundido (limitación física) |
| S1.5 | `docs/modelo_wu/paso01.md:126` | inconsistencia física de alcance limitado |  | C1 | Discrepancia entre la densidad de referencia y la densidad del sólido (inconsistencia física de alcance limitado) |
| S1.6 | `docs/modelo_wu/paso01.md:181` | información insuficiente |  |  | Coeficiente de reflexión no reportado (información insuficiente) |
| S1.7 | `docs/modelo_wu/paso01.md:185` | consistencia física |  |  | Magnitud de la absorción volumétrica (consistencia física) |
| S1.8 | `docs/modelo_wu/paso01.md:196` |  |  |  | Errata en la Tabla 2.1 |
| S1.9 | `docs/modelo_wu/paso01.md:222` | consistencia matemática |  |  | Coherencia de los parámetros cinéticos (consistencia matemática) |
| S1.10 | `docs/modelo_wu/paso01.md:228` | consistencia física |  |  | Energía de despolimerización (consistencia física) |
| S2.1 | `docs/modelo_wu/paso02.md:29` | información insuficiente |  |  | Ecuaciones del circuito no documentadas (información insuficiente) |
| S2.2 | `docs/modelo_wu/paso02.md:33` | consistencia |  |  | Régimen de la descarga (consistencia) |
| S2.3 | `docs/modelo_wu/paso02.md:44` | supuesto implícito |  |  | Resistencia e inductancia constantes (supuesto implícito) |
| S2.4 | `docs/modelo_wu/paso02.md:69` | información insuficiente |  |  | Tensión no definida (información insuficiente) |
| S2.5 | `docs/modelo_wu/paso02.md:73` | inconsistencia física |  |  | Cambio de signo de $V_C I$ (inconsistencia física) |
| S2.6 | `docs/modelo_wu/paso02.md:77` | pendiente de verificación |  |  | Comparación con la Fig. 2.8 (pendiente de verificación) |
| S2.7 | `docs/modelo_wu/paso02.md:91` | inconsistencia física condicionada a S2.6 |  |  | Balance de energía con la lectura $\lvert V_C I\rvert$ (inconsistencia física condicionada a S2.6) |
| S2.8 | `docs/modelo_wu/paso02.md:102` | supuesto explícito |  | C2 | Origen de la fracción del 5 % (supuesto explícito) |
| S2.9 | `docs/modelo_wu/paso02.md:122` | consistencia física |  |  | Tendencias con la inductancia (consistencia física) |
| S3.1 | `docs/modelo_wu/paso03.md:35` | inconsistencia matemática |  | C3 | La Ec. 2.2 no es solución de la Ec. 2.1 (inconsistencia matemática) |
| S3.2 | `docs/modelo_wu/paso03.md:92` | consistencia matemática |  |  | Coherencia del término de generación (consistencia matemática) |
| S3.3 | `docs/modelo_wu/paso03.md:96` | consistencia física |  |  | Relevancia de la generación volumétrica (consistencia física) |
| S3.4 | `docs/modelo_wu/paso03.md:118` | inconsistencia matemática |  |  | Signo de la condición de frontera (inconsistencia matemática) |
| S3.5 | `docs/modelo_wu/paso03.md:141` | inconsistencia física |  | C3 | Doble contabilización de la energía del arco (inconsistencia física) |
| S3.6 | `docs/modelo_wu/paso03.md:178` | consistencia física |  | C3, C4 | Emisión radiativa (consistencia física) |
| S3.7 | `docs/modelo_wu/paso03.md:198` | consistencia |  |  | Influencia de la condición en la cola (consistencia) |
| S3.8 | `docs/modelo_wu/paso03.md:214` | información insuficiente |  |  | Temperatura inicial no especificada (información insuficiente) |
| S3.9 | `docs/modelo_wu/paso03.md:218` | pendiente de verificación |  | C2 | Tiempo hasta la fusión (pendiente de verificación) |
| S4.1 | `docs/modelo_wu/paso04.md:29` | inconsistencia matemática | tipo A | C5 | Signo igual omitido en la Ec. 2.6 (inconsistencia matemática) |
| S4.2 | `docs/modelo_wu/paso04.md:70` | consistencia matemática | tipo A |  | Estructura de la ecuación (consistencia matemática) |
| S4.3 | `docs/modelo_wu/paso04.md:74` | inconsistencia física, la misma de S3.5 | tipo A | C4 | Absorción volumétrica en el fundido (inconsistencia física, la misma de S3.5) |
| S4.4 | `docs/modelo_wu/paso04.md:106` | consistencia matemática | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) |  | Forma de Arrhenius y signo del sumidero (consistencia matemática) |
| S4.5 | `docs/modelo_wu/paso04.md:110` | consistencia | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) |  | Constante de los gases por unidad de masa (consistencia) |
| S4.6 | `docs/modelo_wu/paso04.md:114` | consistencia física | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) |  | Magnitud y localización del sumidero (consistencia física) |
| S4.7 | `docs/modelo_wu/paso04.md:136` | inconsistencia matemática, la misma de S3.4 | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) | C3 | Signo de la condición de frontera (inconsistencia matemática, la misma de S3.4) |
| S4.8 | `docs/modelo_wu/paso04.md:140` | inconsistencia matemática | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) |  | Término convectivo de la Fig. 2.3 (inconsistencia matemática) |
| S4.9 | `docs/modelo_wu/paso04.md:158` | información insuficiente | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) |  | Calor específico y referencia del término convectivo (información insuficiente) |
| S4.10 | `docs/modelo_wu/paso04.md:162` | pendiente de verificación | tipo A (S4.7 y S4.8); tipo B (S4.9 y S4.10) | C3, C5 | Magnitud del término convectivo (pendiente de verificación) |
| S5.1 | `docs/modelo_wu/paso05.md:33` | inconsistencia matemática, la misma de S3.4 | tipo A | C3 | Convención de signos (inconsistencia matemática, la misma de S3.4) |
| S5.2 | `docs/modelo_wu/paso05.md:41` | información insuficiente | tipo A |  | Parámetros de la interfaz sin valor numérico (información insuficiente) |
| S5.3 | `docs/modelo_wu/paso05.md:45` | inconsistencia física | tipo A | C6 | Flujo del arco sumado en la interfaz (inconsistencia física) |
| S5.4 | `docs/modelo_wu/paso05.md:93` | pendiente de verificación | tipo A |  | El espesor fundido de la Fig. 2.10 excede la conducción permitida por la Tabla 2.1 (pendiente de verificación) |
| S5.5 | `docs/modelo_wu/paso05.md:142` | inconsistencia matemática | tipo A | C7 | Recesión contabilizada dos veces (inconsistencia matemática) |
| S6.1 | `docs/modelo_wu/paso06.md:23` | consistencia matemática | tipo C (S6.2) |  | Coherencia con el sumidero de energía (consistencia matemática) |
| S6.2 | `docs/modelo_wu/paso06.md:29` | supuesto implícito | tipo C (S6.2) |  | Liberación inmediata de la masa que reacciona (supuesto implícito) |
| S6.3 | `docs/modelo_wu/paso06.md:33` | consistencia numérica | tipo C (S6.2) |  | Resolución numérica de la capa de reacción (consistencia numérica) |
| S6.4 | `docs/modelo_wu/paso06.md:53` | consistencia | tipo B (S6.4 y S6.6) | C1 | Signo y significado de la recesión (consistencia) |
| S6.5 | `docs/modelo_wu/paso06.md:57` | consistencia | tipo B (S6.4 y S6.6) |  | Coherencia entre las Figs. 2.8 y 2.10 (consistencia) |
| S6.6 | `docs/modelo_wu/paso06.md:69` | pendiente de verificación | tipo B (S6.4 y S6.6) | C1, C2, C6 | Masa por pulso en mis simulaciones (pendiente de verificación) |
| S7.1 | `docs/modelo_wu/paso07.md:27` | información insuficiente | tipo A | C5 | Subíndices que cambian de significado (información insuficiente) |
| S7.2 | `docs/modelo_wu/paso07.md:41` | información insuficiente | tipo A | C8 | Fuente interna conservada (información insuficiente) |
| S7.3 | `docs/modelo_wu/paso07.md:67` | consistencia | tipo A (signo); tipo B ($T_\infty$) | C3 | Estructura de las condiciones (consistencia) |
| S7.4 | `docs/modelo_wu/paso07.md:71` | consistencia | tipo A (signo); tipo B ($T_\infty$) | C6 | Condición de Stefan de la etapa (consistencia) |
| S7.5 | `docs/modelo_wu/paso07.md:89` | limitación física | tipo C | C3 | La cinética del modelo no produce ablación después de la descarga (limitación física) |
| S8.1 | `docs/modelo_wu/paso08.md:29` | consistencia | tipo B |  | Definición de la transformación (consistencia) |
| S8.2 | `docs/modelo_wu/paso08.md:33` | información insuficiente | tipo B |  | Transformación indefinida en los cambios de etapa (información insuficiente) |
| S8.3 | `docs/modelo_wu/paso08.md:61` | consistencia matemática | tipo A |  | Derivadas de la transformación (consistencia matemática) |
| S8.4 | `docs/modelo_wu/paso08.md:88` | consistencia, con la fuente en volumen omitida | tipo A | C4 | Ecuación del sólido (consistencia, con la fuente en volumen omitida) |
| S8.5 | `docs/modelo_wu/paso08.md:92` | inconsistencia matemática | tipo A | C9 | Falta el cuadrado en el factor difusivo de la Ec. 2.26 (inconsistencia matemática) |
| S9.1 | `docs/modelo_wu/paso09.md:27` | consistencia matemática | tipo B |  | Suma de la serie geométrica (consistencia matemática) |
| S9.2 | `docs/modelo_wu/paso09.md:37` | información insuficiente | tipo B |  | Número de celdas y orientación de la progresión (información insuficiente) |
| S9.3 | `docs/modelo_wu/paso09.md:49` | pendiente de verificación | tipo B | C10 | Resolución de la capa de reacción (pendiente de verificación) |
| S10.1 | `docs/modelo_wu/paso10.md:27` | consistencia | tipo B |  | Solución analítica (consistencia) |
| S10.2 | `docs/modelo_wu/paso10.md:35` | información insuficiente | tipo B |  | Propiedades distintas de la Tabla 2.1 (información insuficiente) |
| S10.3 | `docs/modelo_wu/paso10.md:47` | limitación física | tipo B |  | Alcance de la validación térmica (limitación física) |
| S10.4 | `docs/modelo_wu/paso10.md:81` | consistencia | tipo B (S10.5) |  | Estructura de las expresiones de Kemp (consistencia) |
| S10.5 | `docs/modelo_wu/paso10.md:95` | pendiente de verificación | tipo B (S10.5) |  | Diferencia de entalpía no reportada (pendiente de verificación) |
| S10.6 | `docs/modelo_wu/paso10.md:99` | limitación física | tipo B (S10.5) |  | El régimen estacionario no se alcanza durante el pulso (limitación física) |
| S11.1 | `docs/modelo_wu/paso11.md:23` | pendiente de verificación | tipo B (S11.2); tipo C (S11.4, emisión de partículas) | C6 | Contraste de los resultados con los pasos anteriores (pendiente de verificación) |
| S11.2 | `docs/modelo_wu/paso11.md:49` | información insuficiente | tipo B (S11.2); tipo C (S11.4, emisión de partículas) |  | Inductancia externa o total (información insuficiente) |
| S11.3 | `docs/modelo_wu/paso11.md:62` | consistencia física | tipo B (S11.2); tipo C (S11.4, emisión de partículas) |  | Tendencias con la inductancia (consistencia física) |
| S11.4 | `docs/modelo_wu/paso11.md:74` | pendiente de verificación | tipo B (S11.2); tipo C (S11.4, emisión de partículas) | C1, C6, C10 | Masa total frente a flujo másico máximo (pendiente de verificación) |

## Correcciones

| Id | Ubicación | Título | Viene de |
|---|---|---|---|
| C1 | `docs/correcciones/c01.md:1` | Densidad de referencia (corrección propuesta) | Paso 1, fila "Densidad de referencia" (Tabla 2.1 y Ec. 2.14). |
| C2 | `docs/correcciones/c02.md:1` | Flujo de calor a la superficie (corrección propuesta) | Paso 2, fila "Flujo de calor a la superficie" (p. 30, Fig. 2.8). |
| C3 | `docs/correcciones/c03.md:1` | Convención de signos del eje | Paso 3, filas "Absorción en volumen" y "Condición en la superficie" (Ecs. 2.1 y 2.4). La misma corrección se aplica a las Ecs. 2.10, 2.11 a 2.12 y 2.18 a 2.19, que reviso en los pasos siguientes. |
| C4 | `docs/correcciones/c04.md:1` | Energía del arco contada dos veces | Paso 3, fila "Condición en la superficie" (Ecs. 2.3 y 2.4). Lo mismo ocurre en la etapa de cambio de fase (Ecs. 2.7 y 2.10). |
| C5 | `docs/correcciones/c05.md:1` | Interfaz y superficie fundida en la etapa de cambio de fase (corrección propuesta para el término convectivo) | Paso 4 (cambio de fase, Ecs. 2.6 a 2.10), filas "Continuidad de temperatura en la interfaz" (S4.1) y "Condición de frontera en la superficie fundida" (S4.7 a S4.10). |
| C6 | `docs/correcciones/c06.md:1` | Condición de Stefan sin el flujo del arco en la interfaz | Paso 5 (frente de fusión, Ecs. 2.11 a 2.13), fila "Condición de Stefan en la interfaz" (S5.1 a S5.3). |
| C7 | `docs/correcciones/c07.md:1` | Posición de la interfaz referida al inicio de la fusión | Paso 5 (frente de fusión, Ecs. 2.11 a 2.13), fila "Posición de la interfaz" (S5.5). |
| C8 | `docs/correcciones/c08.md:1` | Notación y sumidero de la etapa de enfriamiento | Paso 7 (enfriamiento natural, Ecs. 2.16 a 2.20), filas "Conducción durante el enfriamiento" (S7.1 y S7.2) y "Condiciones de frontera durante el enfriamiento" (S7.3). |
| C9 | `docs/correcciones/c09.md:1` | Ecuación transformada del fundido | Paso 8 (transformación de coordenadas, Ecs. 2.21 y 2.23 a 2.26), fila "Ecuaciones de conducción transformadas" (S8.4 y S8.5). |
| C10 | `docs/correcciones/c10.md:1` | Orientación y resolución de la malla (corrección propuesta) | Paso 9 (malla, Ec. 2.22), fila "Discretización de los dominios transformados" (S9.2 y S9.3). |

## Ecuaciones de Wu

| Ec. | Formulación transcrita en | Citada en |
|---|---|---|
| 2.1 | `docs/modelo_wu/paso03.md:17` | 04_acople, c02, c03, paso00, paso01, paso02, paso03, paso04, paso05, paso07, paso08 |
| 2.2 | `docs/modelo_wu/paso03.md:21` | c03, paso01, paso02, paso03, paso05 |
| 2.3 | `docs/modelo_wu/paso03.md:78` | c03, c04, c06, c09, paso00, paso01, paso03, paso04, paso05, paso07, paso08 |
| 2.4 | `docs/modelo_wu/paso03.md:104` | c03, c04, c05, paso00, paso01, paso02, paso03, paso04, paso07 |
| 2.5 | `docs/modelo_wu/paso03.md:190` | c03, c08, paso00, paso03, paso07 |
| 2.6 | `docs/modelo_wu/paso04.md:17` | 04_acople, c02, c05, paso00, paso03, paso04, paso05, paso06, paso08, paso11 |
| 2.7 | `docs/modelo_wu/paso04.md:55` | c04, c09, paso00, paso01, paso04, paso08 |
| 2.8 | `docs/modelo_wu/paso04.md:88` | 03_fisica_material, c08, paso00, paso01, paso04, paso06, paso07 |
| 2.9 | `docs/modelo_wu/paso04.md:90` | paso01, paso04 |
| 2.10 | `docs/modelo_wu/paso04.md:126` | 04_acople, c03, c05, c08, paso01, paso02, paso04, paso05, paso06, paso07, paso09, paso11 |
| 2.11 | `docs/modelo_wu/paso05.md:13` | c03, c05, c06, c07, c08, paso01, paso04, paso05, paso06, paso07, paso09, paso11 |
| 2.12 | `docs/modelo_wu/paso05.md:15` | c06, c07, paso05 |
| 2.13 | `docs/modelo_wu/paso05.md:130` | 04_acople, c06, paso05 |
| 2.14 | `docs/modelo_wu/paso06.md:43` | 04_acople, c01, c07, paso00, paso01, paso04, paso05, paso06 |
| 2.15 | `docs/modelo_wu/paso06.md:15` | 03_fisica_material, 04_acople, c01, paso00, paso01, paso06, paso07 |
| 2.16 | `docs/modelo_wu/paso07.md:15` | c06, c08, paso00, paso01, paso06, paso07 |
| 2.17 | `docs/modelo_wu/paso07.md:17` | paso07 |
| 2.18 | `docs/modelo_wu/paso07.md:53` | c08, paso07 |
| 2.19 | `docs/modelo_wu/paso07.md:55` | paso07 |
| 2.20 | `docs/modelo_wu/paso07.md:57` | paso07 |
| 2.21 | `docs/modelo_wu/paso08.md:13` | c08, c09, paso07, paso08 |
| 2.22 | `docs/modelo_wu/paso09.md:17` | c09, c10, paso00, paso04, paso06, paso08, paso09 |
| 2.23 | `docs/modelo_wu/paso08.md:51` | paso08 |
| 2.24 | `docs/modelo_wu/paso08.md:53` | paso08 |
| 2.25 | `docs/modelo_wu/paso08.md:78` | c09, paso01, paso08 |
| 2.26 | `docs/modelo_wu/paso08.md:80` | 04_acople, paso08 |
| 2.27 | `docs/modelo_wu/paso10.md:17` | c10, paso01, paso09, paso10 |
| 2.28 | `docs/modelo_wu/paso10.md:69` | paso10 |
| 2.29 | `docs/modelo_wu/paso10.md:71` | paso02, paso10 |

## Diagramas y simulaciones

| Recurso | Usado en |
|---|---|
| `paso0_dominio` | `docs/modelo_wu/paso00.md:21` |
| `paso1_anatomia` | `docs/modelo_wu/paso01.md:47` |
| `paso1_propiedades.ipynb` | `docs/modelo_wu/paso01.md:104` |
| `paso2_circuito` | `docs/modelo_wu/paso02.md:21` |
| `paso2_fuente.ipynb` | `docs/modelo_wu/paso02.md:106` |
| `paso3_convencion` | `docs/modelo_wu/paso03.md:9` |
| `paso3_error_absorcion` | `docs/modelo_wu/paso03.md:27` |
| `paso3_error_signo` | `docs/modelo_wu/paso03.md:108` |
| `paso3_error_energia` | `docs/modelo_wu/paso03.md:110` |
| `paso3_calentamiento.ipynb` | `docs/modelo_wu/paso03.md:230` |
| `paso4_balance` | `docs/modelo_wu/paso04.md:9` |
| `paso4_error_dimensiones` | `docs/modelo_wu/paso04.md:21` |
| `paso4_cambio_fase.ipynb` | `docs/modelo_wu/paso04.md:184` |
| `paso5_error_interfaz` | `docs/modelo_wu/paso05.md:25` |
| `paso5_frente` | `docs/modelo_wu/paso05.md:85` |
| `paso5_interfaz.ipynb` | `docs/modelo_wu/paso05.md:124` |
| `paso5_error_recesion` | `docs/modelo_wu/paso05.md:134` |
| `paso6_masa` | `docs/modelo_wu/paso06.md:9` |
| `paso6_ablacion.ipynb` | `docs/modelo_wu/paso06.md:87` |
| `paso7_retardo` | `docs/modelo_wu/paso07.md:9` |
| `paso7_enfriamiento.ipynb` | `docs/modelo_wu/paso07.md:113` |
| `paso8_error_factor` | `docs/modelo_wu/paso08.md:21` |
| `paso8_transformacion.ipynb` | `docs/modelo_wu/paso08.md:118` |
| `paso9_malla` | `docs/modelo_wu/paso09.md:9` |
| `paso9_malla.ipynb` | `docs/modelo_wu/paso09.md:81` |
| `paso10_regimen` | `docs/modelo_wu/paso10.md:9` |
| `paso10_validacion.ipynb` | `docs/modelo_wu/paso10.md:119` |
| `paso11_inductancia` | `docs/modelo_wu/paso11.md:9` |
| `paso11_resultados.ipynb` | `docs/modelo_wu/paso11.md:82` |
| `fisica_material.ipynb` | `docs/03_fisica_material.md:99` |
| `fisica_material.ipynb` | `docs/03_fisica_material.md:196` |
| `fisica_relojes` | `docs/03_fisica_material.md:376` |
| `fisica_material.ipynb` | `docs/03_fisica_material.md:403` |
| `fisica_material.ipynb` | `docs/03_fisica_material.md:526` |
| `fisica_regimenes` | `docs/03_fisica_material.md:544` |
| `acople_tau.ipynb` | `docs/04_acople.md:59` |
| `acople_caminos` | `docs/04_acople.md:131` |
| `acople_flujo` | `docs/04_acople.md:220` |
| `acople_tau.ipynb` | `docs/04_acople.md:288` |

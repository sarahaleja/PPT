# PPT: Ablación del PTFE en propulsores de plasma pulsado

Reconstrucción y auditoría, paso a paso, del modelo de ablación por arco del PTFE de
Wu et al. (2025), como base para un modelo de ablación anclado en la física del material.

Trabajo de grado en Ingeniería Física, Universidad del Cauca.

## Contenido

| Archivo | Qué contiene |
|---|---|
| [`docs/01_modelo_wu.md`](docs/01_modelo_wu.md) | El modelo de Wu et al., capítulo 2, paso a paso: ecuaciones de partida a la izquierda, estado y análisis a la derecha |
| [`docs/02_correcciones.md`](docs/02_correcciones.md) | Correcciones de los pasos con estado Error y correcciones propuestas para pasos ambiguos |
| [`docs/03_fisica_material.md`](docs/03_fisica_material.md) | Física del material: bloque invariante y tiempos característicos (en construcción) |
| [`docs/04_acople.md`](docs/04_acople.md) | Vacíos del modelo de Wu y cómo se cierran con la física del material (en construcción) |
| [`animaciones/`](animaciones/) | Animaciones de apoyo: cada una tiene su generador en Python, el fragmento interactivo y una imagen fija para GitHub |
| [`simulaciones/`](simulaciones/) | Notebooks de verificación numérica, ejecutables en Google Colab |
| [`scripts/md_a_html.py`](scripts/md_a_html.py) | Convierte los documentos `.md` en páginas de hoja dividida |

## Cómo leer los pasos

- **Ecuaciones de partida:** lo que plantean los autores, qué significa cada término y para qué sirve en el paso siguiente.
- **Estado y análisis:** supuestos, fronteras y verificación. Clasificación: consistencia, supuesto, información insuficiente, limitación, inconsistencia o pendiente de verificación.

## Estado

| Paso | Tema | Estado |
|---|---|---|
| 0 | Formulación del problema y supuestos globales | Supuestos implícitos |
| 1 | Propiedades del PTFE (Tabla 2.1) | Información insuficiente; inconsistencia física de alcance limitado (C1) |
| 2 | Acoplamiento entre la descarga y la superficie | Información insuficiente; pendiente de verificación (C2) |
| 3 | Calentamiento sin fusión (Ecs. 2.1 a 2.5) | Inconsistencias matemática y física (C3 y C4) |
| 4 | Cambio de fase y despolimerización (Ecs. 2.6 a 2.10) | Pendiente |
| 5 | Interfaz sólido y fundido (Ecs. 2.11 a 2.13) | Pendiente |
| 6 | Flujo másico y recesión (Ecs. 2.14 a 2.15) | Pendiente |
| 7 | Enfriamiento natural (Ecs. 2.16 a 2.20) | Pendiente |
| 8 | Transformación de coordenadas (Ecs. 2.21, 2.23 a 2.26) | Pendiente |
| 9 | Malla (Ec. 2.22) | Pendiente |
| 10 | Validación (Ecs. 2.27 a 2.29) | Pendiente |
| 11 | Resultados y consistencia (Figs. 2.8 a 2.14) | Pendiente |

## Regenerar las páginas

```bash
pip install markdown
python3 animaciones/generar_paso0_dominio.py
python3 animaciones/generar_paso1_anatomia.py
python3 animaciones/generar_paso2_circuito.py
python3 animaciones/generar_paso3_diagramas.py
python3 animaciones/generar_paso3_errores.py
python3 scripts/md_a_html.py docs/01_modelo_wu.md paginas/modelo_wu.html
python3 scripts/md_a_html.py docs/02_correcciones.md paginas/correcciones.html
```

## Fuente y licencia

- Modelo original: Wu, J. et al. (2025). *Numerical Simulation of Pulsed Plasma Thruster*, cap. 2.
  Springer. https://doi.org/10.1007/978-981-97-7958-1_2. Publicado en acceso abierto bajo
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); las ecuaciones se reproducen con atribución.
- Textos de este repositorio: CC BY 4.0. Código: MIT.

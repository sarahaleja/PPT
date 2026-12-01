# Formato de los documentos (trasladado sin cambios desde CLAUDE.md)

## Formato de los documentos

Paso (en `docs/01_modelo_wu.md`), ver Pasos 0 a 3 como modelo:

```
## Paso N: Título descriptivo
**Objetivo:** ...
**Referencia en el modelo original:** sección, Ecs., páginas.
(párrafo y diagramas generales del paso)
### Nombre de la fila
#### Formulación original
... *Función en el modelo.* ...
#### Evaluación
**Clasificación: <categoría dominante de la fila>**
**SN.k · Título (categoría)**
*Fundamento físico.* / *Demostración.* con *Paso k.* y ecuación aparte / *Evaluación cuantitativa.* /
*Origen de la inconsistencia.* / *Implicaciones sobre el modelo.*
Vacío: tipo A | B | C (desde el Paso 4)
[Ver corrección Cn](02_correcciones.md#cn)
[Ver simulación del Paso N](https://colab.research.google.com/github/sarahaleja/PPT/blob/main/simulaciones/pasoN_nombre.ipynb)
> **Síntesis del paso N:** ...
>
> **Implicación para el paso siguiente:** ...
```

- Inconsistencias: siempre una *Demostración* (cuenta explícita hasta la contradicción) y su representación gráfica
  (diagrama en la columna izquierda, SVG de 520 px de ancho, o en el encabezado del paso si explica varias filas).
- Corrección (en `docs/02_correcciones.md`): `<a id="cn"></a>`, `## Cn: Título (corrección propuesta si aplica)`, filas con
  `#### Planteamiento de Wu` y `#### Corrección`, nota de *Alcance* y bloque de resultado.
- Matemáticas: no usar `\,` (GitHub lo altera); usar `~`. En tablas usar `\lvert ... \rvert` en vez de `|`.
- Sin gráficas de matplotlib en los documentos. Solo diagramas explicativos en `animaciones/` (generador .py + SVG fijo para GitHub;
  si existe `NOMBRE.html`, el conversor reemplaza la imagen por ese fragmento interactivo). Página limitada a 1180 px.
- Numeración de supuestos por paso: S0.x, S1.x, ... Corrección siguiente: C11.

## Construir y verificar

```
pip install markdown
python3 animaciones/generar_*.py
python3 scripts/md_a_html.py docs/modelo_wu paginas/modelo_wu.html
python3 scripts/md_a_html.py docs/correcciones paginas/correcciones.html
python3 scripts/md_a_html.py docs/03_fisica_material.md paginas/fisica_material.html
```

- Una sola verificación por bloque: generar, revisar errores de JS y una captura con Playwright. MathJax está incluido en
  `vendor/mathjax/tex-svg.js` (las páginas lo cargan de ahí y solo usan el CDN como respaldo), así que las capturas locales funcionan sin red.
- Notebooks de Colab autocontenidos (sin importar archivos del repo); ejecutar su código antes de subir.
- Simulación reutilizable: `simulaciones/propiedades_wu.py`, `circuito_wu.py`, `etapa1_wu.py`. Para los pasos 4–7 escribir un único
  simulador de las tres etapas y reusarlo.
- Ritmo: dos pasos por turno (4–5, 6–7, 8–9, 10–11); respuestas cortas en el chat.


# Pendientes

Cada pendiente con identificador P-n y su dependencia.

## P-1. Desarrollar `docs/03_fisica_material.md`

Desarrollado en la rama `fisica-material` (1 dic 2026), secciones 1 a 6 con mapa de regímenes; decisiones en D-5, cuentas en V-6.
Quedan los pendientes de la tabla "Resumen de pendientes del bloque" del propio documento; el crítico es P-5.
Sin fusionar a `main` hasta la autorización de Sarah. `04_acople.md` no se actualizó: su columna "Cómo se cierra" puede citar
ahora las secciones de `03`.

## P-5. Coeficiente de difusión $D_v(T)$ del C₂F₄ en PTFE fundido

Decide el régimen de la piel de reacción: umbral $D_v^*$ ≈ 0.4 a 1×10⁻⁹ m²/s a 1440 K, en el centro del intervalo inferido
de 10⁻¹¹ a 10⁻⁸ m²/s (`03`, sección 5). Falta una fuente o una estimación con incertidumbre menor que un orden de magnitud.
Depende de una búsqueda bibliográfica (difusión de moléculas pequeñas en fluoropolímeros fundidos).

## P-6. Espesor de la piel de reacción en `03`

En `04`, sección 4, el espesor efectivo que da mi simulación es 9 a 12 nm (10.7 nm en el máximo), no los 3 nm de S9.3 y de `03`,
sección 5, estimados con el flujo total del arco; con él, Da = 1 en $D_v$ = 1.6×10⁻⁹ m²/s en lugar de 0.4 a 1×10⁻⁹. Revisar `03`
con autorización de Sarah. Depende de la reunión con Coral (D-6).

## P-2. Relación de la validación de Wu con los escenarios de Gatsonis et al. (2007)

No verificada (Paso 10). Depende de leer Gatsonis como imagen (ver `contexto/fuentes.md`).

## P-3. Fichas bibliográficas

Crear `bibliografia/fichas/` (plan, condición C-2), empezando por Wu y Gatsonis.

## P-4. Medición real de tokens de las cuatro pruebas comparativas

Procedimiento en `contexto/pruebas_comparativas.md`. Requiere ejecutar las tareas con `claude -p --output-format json` en ambas ramas; no se hizo en la sesión de la reorganización por falta de contexto.

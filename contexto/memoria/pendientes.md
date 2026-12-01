# Pendientes

Cada pendiente con identificador P-n y su dependencia.

## P-1. Desarrollar `docs/03_fisica_material.md`


- Fuente principal: Drive, "Sarah Cabeza/versiones/marco_teoricoult.docx" (id 1Az8Ozm2smm-_DBtqbXBtuR7AVz20cF5l,
  la versión más reciente, 16 nov 2026). Leerlo con `read_file_content` antes de escribir; contrastar cada valor del borrador actual.
- Mismo registro que `01`: secciones con tabla (magnitud, valor, origen, estado epistémico: medido, calculado, inferido, pendiente),
  párrafos argumentativos y cuentas como "*Paso k.*" con ecuación aparte. Aquí sí van los datos del material de Sarah.
- Contenido: (1) estabilidad molecular y relación con H_p y E_T de Wu; (2) estructura, cristalinidad y densidad (cierra C1: ρ = 2169);
  (3) propiedades térmicas y su rango de validez en el fundido (cierra S1.1); (4) relojes τ_0, τ_quim, τ_th, τ_trans, τ_ac, τ_visc
  evaluados en el pulso (µs, nm) con los números de la auditoría; (5) Da en la piel de reacción y el umbral de D_v; (6) mapa de
  regímenes (diagrama SVG). Cada sección termina indicando qué vacío B o C de `04_acople.md` cierra.
- La pestaña ya existe: `paginas/fisica_material.html`, enlazada desde `index.html` (tarjeta "En construcción"; cambiar el estado al terminar).
- Pendiente crítico: D_v(T) del C₂F₄ en PTFE fundido (sin dato: declarar rango y sensibilidad de Da).


## P-2. Relación de la validación de Wu con los escenarios de Gatsonis et al. (2007)

No verificada (Paso 10). Depende de leer Gatsonis como imagen (ver `contexto/fuentes.md`).

## P-3. Fichas bibliográficas

Crear `bibliografia/fichas/` (plan, condición C-2), empezando por Wu y Gatsonis.

## P-4. Medición real de tokens de las cuatro pruebas comparativas

Procedimiento en `contexto/pruebas_comparativas.md`. Requiere ejecutar las tareas con `claude -p --output-format json` en ambas ramas; no se hizo en la sesión de la reorganización por falta de contexto.

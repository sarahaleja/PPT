---
name: auditoria-fisica
description: "Metodología de auditoría física por niveles R, F, C y M."
disable-model-invocation: true
---

# auditoria-fisica

1. Declara el nivel: R (reproducción de Wu), F (consistencia física), C (corrección propuesta) o M (modelo nuevo). Fuente de verdad: R, el PDF de Wu en las páginas de la ficha; F, principios y cuentas; C, `docs/correcciones/` y la verificación numérica; M, `docs/03_fisica_material.md` y `docs/04_acople.md`.
2. Localiza el elemento en `contexto/indice.md` y lee solo su rango.
3. Comprueba en orden: conservación de energía y masa (integra sobre el dominio), signos con la convención C3, órdenes de magnitud frente a 10⁹ W/m², µs y nm, dominio de validez de las propiedades (S1.1).
4. Consulta `contexto/memoria/estado.md` para no repetir hallazgos de C1 a C10.
5. Entrega el hallazgo con cuenta reproducible; no edites el documento sin autorización.

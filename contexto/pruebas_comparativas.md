# Pruebas comparativas

## Estimación determinista de contexto cargado (protocolo de lectura; bytes ≈ 4 × tokens)

Antes: rama `main` (documento monolítico y `CLAUDE.md` de 149 líneas). Después: rama `reorganizacion-repositorio` siguiendo el protocolo de `CLAUDE.md`. Es una cota del texto que la tarea obliga a cargar, no una medición de tokens.

| Tarea | Antes (KB) | Después (KB) | Reducción |
|---|---|---|---|
| 1. Auditar S5.3 y reproducir sus cifras | 138.8 | 16.1 | 88 % |
| 2. Dónde se usa C6 y qué cambia | 158.6 | 6.2 | 96 % |
| 3. Regenerar y verificar el sitio | 11.2 | 2.7 | 76 % |
| 4. Corrección de escritura localizada (un paso) | 141.5 | 21.6 | 85 % |

Además, `CLAUDE.md` se carga en cada turno: 11.2 KB antes, 2.7 KB después.

## Medición real de tokens (pendiente P-4)

Procedimiento: ejecutar cada tarea con `claude -p --output-format json` en una copia limpia de cada rama, con el mismo enunciado, y registrar por mensaje `input_tokens`, `output_tokens`, `cache_creation_input_tokens` y `cache_read_input_tokens` de la sesión principal y de cada subagente, el tiempo total, los archivos leídos (llamadas Read y Grep), la calidad sobre una lista cerrada de cifras y veredictos del documento validado, y la salida de `scripts/verificar.py`. La documentación de la versión 2.1.333 no garantiza los campos de uso en las transcripciones ni la ubicación de las de subagentes; si un campo no aparece, se anota como no disponible.

---
name: cierre-sesion
description: "Registro de avances y cierre de sesión."
disable-model-invocation: true
---

# cierre-sesion

1. Actualiza solo lo que cambió en `contexto/memoria/`: estado (una línea por paso), decisiones D-n, hipótesis H-n, validaciones V-n, pendientes P-n. Un dato en un solo archivo; los demás lo citan.
2. `python3 scripts/indice.py` y `python3 scripts/verificar.py`; si hubo un cambio de contenido autorizado, `--referencia` en el mismo commit y dilo en el mensaje.
3. `python3 scripts/verificar.py --rutas` con las rutas tocadas para detectar archivos fuera de lugar, incluidos los no rastreados.
4. Commit con la autoría de Sarah (ver `CLAUDE.md`) y push de la rama.

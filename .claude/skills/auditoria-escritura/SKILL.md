---
name: auditoria-escritura
description: "Comprobación de las reglas de escritura científica de Sarah en un archivo o rango."
disable-model-invocation: true
---

# auditoria-escritura

1. Lee `contexto/reglas_escritura.md` (y `contexto/formato_documentos.md` si se trata de estructura).
2. Comprobaciones con Grep sobre el rango: raya y semirraya (`[—–]` salvo notación química), "Paso N" sin nombre ni ecuaciones, igualdades dentro de párrafos, citas de Wu sin página, figuras sin "lectura visual", inferencias sin marcar.
3. Propón cada corrección con la regla que la motiva; no cambies números ni conclusiones.
4. Tras editar: `python3 scripts/verificar.py` debe seguir sin diferencias en la huella científica.

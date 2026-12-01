---
name: auditoria-matematica
description: "Verificación matemática: dimensiones, regla de la cadena, soluciones analíticas y cálculo simbólico."
disable-model-invocation: true
---

# auditoria-matematica

1. Homogeneidad dimensional término a término (escribe las unidades de cada término).
2. Derivadas y cambios de variable con sympy: plantilla en `${CLAUDE_SKILL_DIR}/verificar_simbolico.py`.
3. Soluciones analíticas: sustituye en la ecuación diferencial y en las condiciones de contorno.
4. Series y sumas: verifica la forma cerrada.
5. Registra la verificación en `contexto/memoria/validaciones.md` con un nuevo V-n.

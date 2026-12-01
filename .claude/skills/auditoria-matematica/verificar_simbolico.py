"""Plantilla: comprobar que una transformación o solución cumple su ecuación. Ejecutar con python3."""
import sympy as sp
x, t = sp.symbols("x t")
th = sp.Function("theta")(t)
xi = x / th
# Ejemplo (Ec. 2.23): d(xi)/dt + xi*theta'/theta debe anularse
print(sp.simplify(sp.diff(xi, t) + xi * sp.diff(th, t) / th))

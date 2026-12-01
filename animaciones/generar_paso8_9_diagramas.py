"""Genera los diagramas de los Pasos 8 y 9 (SVG fijos, 520 px de ancho).

paso8_error_factor.svg: el factor difusivo del sólido (Ec. 2.25) y del fundido (Ec. 2.26) frente a la regla de la cadena.
paso9_malla.svg: malla geométrica del sólido y uniforme del fundido, y tamaño de celda frente a la capa de reacción.
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
TINTA, TENUE, ACENTO, CALOR, ROJO, VERDE = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a", "#b3261e", "#2c7a4b"
W = 520
ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:12px}}.n{{font-weight:bold}}.g{{fill:{TENUE}}}'
          f'.r{{fill:{ROJO}}}.v{{fill:{VERDE}}}.a{{fill:{ACENTO}}}.sep{{stroke:#dde2ea}}</style>')


def esc(s):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', s)
    return re.sub(r"\^\{([^}]+)\}", r'<tspan baseline-shift="super" font-size="9">\1</tspan>', s)


def T(x, y, s, clase="t", anc="start"):
    return f'<text x="{x}" y="{y}" class="{clase}" text-anchor="{anc}">{esc(s)}</text>'


def inicio(H, etiqueta):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="{etiqueta}">'
            + ESTILO + '<rect width="100%" height="100%" fill="#ffffff"/>')


def factor():
    H = 270
    p = [inicio(H, "Dos derivadas espaciales dan el factor al cuadrado: la Ec. 2.25 lo tiene, la Ec. 2.26 no, y su término difusivo queda en W/m².")]
    p.append(T(20, 22, "Término difusivo transformado: dos derivadas, dos factores", "t n"))
    p.append(T(20, 52, "∂/∂x = (1/L) ∂/∂u  ⇒  ∂/∂x (k ∂T/∂x) = (1/L^{2}) ∂/∂u (k ∂T/∂u)", "t c"))
    p.append(f'<line x1="20" y1="66" x2="{W - 14}" y2="66" class="sep"/>')
    filas = [(96, "sólido, Ec. 2.25", "L = θ", "1/θ^{2}", "W/m³", "v"),
             (128, "fundido, Ec. 2.26 impresa", "L = s − θ", "1/(s − θ)", "W/m²", "r"),
             (160, "fundido, corregido (C9)", "L = s − θ", "1/(s − θ)^{2}", "W/m³", "v")]
    p.append(T(20, 82, "ecuación", "t c g")); p.append(T(220, 82, "longitud", "t c g"))
    p.append(T(320, 82, "factor", "t c g")); p.append(T(W - 14, 82, "unidades", "t c g", "end"))
    for y, nom, L, f, u, cl in filas:
        p.append(T(20, y, nom, "t")); p.append(T(220, y, L, "t c"))
        p.append(T(320, y, f, f"t n {cl}")); p.append(T(W - 14, y, u, f"t n {cl}", "end"))
    p.append(f'<line x1="20" y1="180" x2="{W - 14}" y2="180" class="sep"/>')
    p.append(T(W / 2, 206, "El miembro izquierdo, ρC ∂T/∂τ, tiene unidades de W/m³.", "t c", "middle"))
    p.append(T(W / 2, 228, "Con el factor impreso, en una capa de 1 µm la difusión", "t c", "middle"))
    p.append(T(W / 2, 246, "quedaría multiplicada por 10^{−6}.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


def malla():
    H = 300
    p = [inicio(H, "La malla del sólido crece en progresión geométrica y la del fundido es uniforme; la capa de reacción mide unos 3 nanómetros, y la temperatura superficial depende del tamaño de celda.")]
    p.append(T(20, 22, "Malla de la Ec. 2.22 y capa de reacción", "t n"))
    x0, xi, xs, y0, h = 24, 360, 470, 40, 50
    p.append(f'<rect x="{x0}" y="{y0}" width="{xi - x0}" height="{h}" fill="#e8ecf2"/>')
    p.append(f'<rect x="{xi}" y="{y0}" width="{xs - xi}" height="{h}" fill="#f3c9a8"/>')
    x = xi; d = 3.0
    while x > x0 + 2:                       # celdas geométricas desde la interfaz hacia la cola
        p.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 + h}" stroke="{TENUE}" stroke-width=".8"/>')
        x -= d; d *= 1.18
    for k in range(12):
        xx = xi + k * (xs - xi) / 12
        p.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + h}" stroke="{CALOR}" stroke-width=".8"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{xs - x0}" height="{h}" fill="none" stroke="{TINTA}" stroke-width="1.5"/>')
    p.append(T(x0, y0 + h + 16, "cola, ξ = 0", "t c g"))
    p.append(T(xi, y0 + h + 16, "θ", "t c", "middle")); p.append(T(xs, y0 + h + 16, "s", "t c", "middle"))
    p.append(T((x0 + xi) / 2, y0 + h + 34, "sólido: n_{2} celdas, razón q = 1.05", "t c", "middle"))
    p.append(T((xi + xs) / 2, y0 + h + 34, "fundido: n_{1} celdas", "t c", "middle"))
    p.append(T(W / 2, y0 + h + 54, "n_{1}, n_{2} y la longitud de la barra no se reportan", "t c g", "middle"))
    p.append(f'<line x1="20" y1="170" x2="{W - 14}" y2="170" class="sep"/>')
    p.append(T(20, 192, "T_{s} máxima frente al tamaño de celda (capa de reacción δ_{r} ≈ 3 nm):", "t c n"))
    xb, k = 90, 1.5                         # 1300 K en xb, 1 K = 1.5 px
    for i, (cel, Ts, col) in enumerate([("80 nm", 1368, TENUE), ("20 nm", 1437, ROJO), ("4 nm", 1483, VERDE)]):
        y = 204 + i * 26
        p.append(T(20, y + 14, cel, "t c"))
        p.append(f'<rect x="{xb}" y="{y}" width="{(Ts - 1300) * k}" height="18" fill="{col}" opacity=".8"/>')
        p.append(T(xb + (Ts - 1300) * k + 6, y + 14, f"{Ts} K" + ("  (Wu: 1439 K)" if Ts == 1437 else ""), "t c n"))
    p.append(T(W / 2, 292, "El flujo másico y el espesor fundido varían menos del 10 % en el mismo intervalo.", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso8_error_factor", factor), ("paso9_malla", malla)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")

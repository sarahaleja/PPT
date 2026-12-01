"""Genera los diagramas del Paso 4 (SVG fijos, 520 px de ancho).

paso4_balance.svg: balance de energía en la superficie fundida según la Ec. 2.10 y el sumidero Q_p de la Ec. 2.8,
                   con las magnitudes en el instante de máxima temperatura superficial.
paso4_error_dimensiones.svg: la Ec. 2.6 impresa y el término convectivo de la Fig. 2.3 frente a la Ec. 2.10.
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
TINTA, TENUE, ACENTO, CALOR, ROJO, VERDE = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a", "#b3261e", "#2c7a4b"
W = 520

ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:12px}}.n{{font-weight:bold}}.g{{fill:{TENUE}}}'
          f'.r{{fill:{ROJO}}}.v{{fill:{VERDE}}}.a{{fill:{ACENTO}}}.borde{{fill:none;stroke:{TINTA};stroke-width:1.5}}'
          f'.sep{{stroke:#dde2ea}}</style>')


def esc(s):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', s)
    return re.sub(r"\^\{([^}]+)\}", r'<tspan baseline-shift="super" font-size="9">\1</tspan>', s)


def T(x, y, s, clase="t", anc="start"):
    return f'<text x="{x}" y="{y}" class="{clase}" text-anchor="{anc}">{esc(s)}</text>'


def inicio(H, etiqueta):
    marcas = "".join(
        f'<marker id="m-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" '
        f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
        for n, c in [("c", CALOR), ("r", ROJO), ("t", TINTA), ("a", ACENTO), ("g", TENUE)])
    return (f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="{etiqueta}"><defs>{marcas}'
            '</defs>' + ESTILO + '<rect width="100%" height="100%" fill="#ffffff"/>')


def balance():
    """Valores de mi simulación de referencia en el instante de máxima T_s (ver notebook del Paso 4)."""
    H = 336
    p = [inicio(H, "Balance de energía en la superficie fundida: entra el flujo del arco; salen la radiación, el término convectivo de la Ec. 2.10 y, en volumen, la energía de despolimerización.")]
    p.append(T(20, 22, "Etapa de cambio de fase: dónde entra y dónde sale la energía", "t n"))
    x0, xm, x1, y0, h = 24, 200, 350, 44, 120
    p.append(f'<rect x="{x0}" y="{y0}" width="{xm - x0}" height="{h}" fill="#e8ecf2"/>')
    p.append(f'<rect x="{xm}" y="{y0}" width="{x1 - xm}" height="{h}" fill="#f3c9a8"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{h}" class="borde"/>')
    p.append(f'<line x1="{xm}" y1="{y0}" x2="{xm}" y2="{y0 + h}" stroke="{CALOR}" stroke-width="2" stroke-dasharray="5 3"/>')
    p.append(T((x0 + xm) / 2, y0 + 22, "sólido (Ec. 2.3)", "t c", "middle"))
    p.append(T((xm + x1) / 2, y0 + 22, "fundido (Ec. 2.7)", "t c", "middle"))
    p.append(T(xm, y0 + h + 16, "s_{m}", "t c", "middle"))
    p.append(T(x1, y0 + h + 16, "s", "t c", "middle"))
    p.append(T(x0, y0 + h + 16, "cola", "t c g"))
    # sumidero en volumen
    p.append(T((xm + x1) / 2, y0 + 62, "Q_{p} < 0", "t n a", "middle"))
    p.append(T((xm + x1) / 2, y0 + 80, "despolimerización", "t c a", "middle"))
    p.append(T((xm + x1) / 2, y0 + 96, "(Ec. 2.8, en volumen)", "t c a", "middle"))
    # flechas de la superficie
    ya, yr, yc = y0 + 28, y0 + 64, y0 + 100
    p.append(f'<line x1="{W - 20}" y1="{ya}" x2="{x1 + 6}" y2="{ya}" stroke="{CALOR}" stroke-width="4" marker-end="url(#m-c)"/>')
    p.append(T(x1 + 12, ya - 8, "(1−R_{r}) I_{0}: entra", "t c"))
    p.append(f'<line x1="{x1 + 6}" y1="{yr}" x2="{x1 + 60}" y2="{yr}" stroke="{TENUE}" stroke-width="1.5" marker-end="url(#m-g)"/>')
    p.append(T(x1 + 66, yr + 4, "σεT_{s}^{4}", "t c g"))
    p.append(f'<line x1="{x1 + 6}" y1="{yc}" x2="{x1 + 110}" y2="{yc}" stroke="{ROJO}" stroke-width="3" marker-end="url(#m-r)"/>')
    p.append(T(x1 + 14, yc + 20, "ṁ C_{s} T_{s}: sale", "t c r"))
    p.append(f'<line x1="20" y1="208" x2="{W - 14}" y2="208" class="sep"/>')
    filas = [(232, "flujo del arco absorbido", "(1−R_{r}) I_{0}", "1.0×10^{9} W/m²", "t"),
             (256, "emisión radiativa", "σεT_{s}^{4}", "2×10^{5} W/m²", "t g"),
             (280, "término convectivo, C_{s} = C_{a}", "ṁ C_{s} T_{s}", "4×10^{8} W/m²", "t r"),
             (304, "despolimerización integrada", "ṁ H_{p}", "2×10^{8} W/m²", "t a")]
    for y, nom, expr, val, cl in filas:
        p.append(T(20, y, nom, "t c"))
        p.append(T(270, y, expr, "t c"))
        p.append(T(W - 14, y, val, f"t c n {cl.split()[-1] if ' ' in cl else ''}", "end"))
    p.append(T(W / 2, H - 6, "ṁ = 150 kg/(m²·s) y T_{s} = 1440 K: Figs. 2.8 y 2.9, lectura visual", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


def dimensiones():
    H = 300
    p = [inicio(H, "La Ec. 2.6 impresa iguala una temperatura con un producto de temperaturas, y el término convectivo de la Fig. 2.3 tiene unidades de W/m³ en una ecuación escrita en W/m².")]
    p.append(T(20, 22, "Dos expresiones que no cumplen la homogeneidad dimensional", "t n"))
    # Ec. 2.6
    p.append(T(20, 56, "Ec. 2.6 impresa:", "t n"))
    p.append(T(150, 56, "T_{c}(s_{m}) = T_{a}(s_{m}) T_{m}", "t"))
    p.append(T(W - 14, 56, "K = K²", "t n r", "end"))
    p.append(T(20, 80, "Lectura con el signo omitido:", "t c g"))
    p.append(T(210, 80, "T_{c}(s_{m}) = T_{a}(s_{m}) = T_{m}", "t c"))
    p.append(T(W - 14, 80, "K = K = K", "t c n v", "end"))
    p.append(f'<line x1="20" y1="98" x2="{W - 14}" y2="98" class="sep"/>')
    # Ec. 2.10 frente a la Fig. 2.3
    p.append(T(20, 126, "Último término de la condición en la superficie:", "t n"))
    filas = [(156, "Ec. 2.10:", "ṁ C_{s} T_{s}", "kg/(m²·s) · J/(kg·K) · K", "W/m²", "v"),
             (186, "Fig. 2.3:", "ṁ C_{s} ∂T_{g}/∂x", "kg/(m²·s) · J/(kg·K) · K/m", "W/m³", "r")]
    for y, rot, expr, u, res, cl in filas:
        p.append(T(20, y, rot, "t"))
        p.append(T(96, y, expr, "t"))
        p.append(T(250, y, u, "t c g"))
        p.append(T(W - 14, y, res, f"t n {cl}", "end"))
    p.append(T(20, 222, "Los demás términos de la condición:", "t c"))
    p.append(T(250, 222, "k ∂T/∂x, (1−R_{r}) I_{0}, σεT_{s}^{4}", "t c"))
    p.append(T(W - 14, 222, "W/m²", "t n v", "end"))
    p.append(f'<line x1="20" y1="242" x2="{W - 14}" y2="242" class="sep"/>')
    p.append(T(W / 2, 268, "Solo la forma de la Ec. 2.10 es dimensionalmente homogénea.", "t n", "middle"))
    p.append(T(W / 2, 288, "C_{s} y T_{g} no se definen en el texto.", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso4_balance", balance), ("paso4_error_dimensiones", dimensiones)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")

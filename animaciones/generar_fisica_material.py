"""Genera los diagramas de docs/03_fisica_material.md (SVG fijos, 520 px de ancho).

fisica_relojes.svg: los relojes del material evaluados en el pulso, sobre un eje logarítmico de tiempo.
fisica_regimenes.svg: mapa de regímenes de la piel de reacción en el plano (D_v, a), con Da = (a/D_v) ε.
Todas las cifras salen de la Tabla 2.1 de Wu et al. y de las cuentas de docs/03_fisica_material.md.
"""
import os, re, math

AQUI = os.path.dirname(os.path.abspath(__file__))
TINTA, TENUE, ACENTO, CALOR, ROJO, VERDE = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a", "#b3261e", "#2c7a4b"
W = 520
ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:12px}}.p{{font-size:11px}}.n{{font-weight:bold}}'
          f'.g{{fill:{TENUE}}}.r{{fill:{ROJO}}}.v{{fill:{VERDE}}}.a{{fill:{ACENTO}}}.sep{{stroke:#dde2ea}}.h{{paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}}</style>')

# Propiedades de la Tabla 2.1 de Wu et al. y cinética
la = lambda T: (87.53 - 0.14 * T + 5.82e-5 * T ** 2) * 1e-2
ra = lambda T: (2.07 - 7e-4 * T) * 1e3
Ca = lambda T: 904.2 + 0.653 * T
aa = lambda T: la(T) / (ra(T) * Ca(T))
AP, BP = 3.1e19, 41769
tq = lambda T: 1 / (AP * math.exp(-BP / T))
EPS = 0.029            # ε a 1440 K (sección 5)


def esc(s):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', s)
    return re.sub(r"\^\{([^}]+)\}", r'<tspan baseline-shift="super" font-size="9">\1</tspan>', s)


def T(x, y, s, clase="t", anc="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{clase}" text-anchor="{anc}">{esc(s)}</text>'


def inicio(H, etiqueta):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="{etiqueta}">'
            + ESTILO + '<rect width="100%" height="100%" fill="#ffffff"/>')


def relojes():
    H = 400
    p = [inicio(H, "Relojes del material en el pulso: tau0 en fracciones de picosegundo, tau acústico de picosegundos a nanosegundos, "
                   "tau térmico de nanosegundos a microsegundos, tau de transporte desconocido entre nanosegundos y microsegundos, "
                   "tau químico de decenas de nanosegundos a decenas de microsegundos y tau viscoso de minutos.")]
    p.append(T(20, 22, "Relojes del material evaluados en la escala del pulso", "t n"))
    x0, x1, d0, d1 = 128, 506, -13, 4
    lg = lambda v: x0 + (math.log10(v) - d0) / (d1 - d0) * (x1 - x0)
    y_ej = 330
    # ventana del pulso: ancho del flujo másico (0.3 µs) a resolidificación (30 µs)
    p.append(f'<rect x="{lg(3e-7):.1f}" y="38" width="{lg(3e-5) - lg(3e-7):.1f}" height="{y_ej - 38}" fill="{CALOR}" opacity=".08"/>')
    p.append(T((lg(3e-7) + lg(3e-5)) / 2, 50, "ventana del pulso", "t p r", "middle"))
    filas = [
        ("τ_{0}", 1.9e-13, 2.2e-12, ACENTO, False, "sólido 1.9×10^{−13} s; fundido 2×10^{−13} a 2×10^{−12} s"),
        ("τ_{ac}", 2.3e-12, 5.2e-10, TINTA, False, "de la piel (3 nm) al fundido (0.34 µm)"),
        ("τ_{th}", 2.6e-10, 3.4e-6, VERDE, False, "δ_{r}^{2}/a a δ^{2}/a del fundido, 1440 K"),
        ("τ_{trans}", 8.9e-10, 8.9e-7, ROJO, True, "δ_{r}^{2}/D_{v}, D_{v} de 10^{−8} a 10^{−11} m²/s"),
        ("τ_{quim}", 4.0e-8, 4.2e-5, CALOR, False, "1/k(T) de 1500 a 1200 K; 2.6×10^{6} s a 700 K"),
        ("τ_{visc}", 172, 1718, TENUE, False, "η/G, 172 a 1718 s"),
    ]
    y = 68
    for nom, a, b, col, punteada, nota in filas:
        p.append(T(20, y + 13, nom, "t n"))
        estilo = f'stroke="{col}" stroke-width="10" stroke-linecap="round"'
        if punteada:
            estilo += ' stroke-dasharray="6 5"'
        p.append(f'<line x1="{lg(a):.1f}" y1="{y + 9}" x2="{lg(b):.1f}" y2="{y + 9}" {estilo} opacity=".85"/>')
        p.append(T(x0, y + 32, nota, "t p g"))
        y += 43
    # flecha de τ_quim a 700 K, fuera del eje
    yq = 68 + 4 * 43 + 9
    p.append(f'<line x1="{lg(4.2e-5) + 8:.1f}" y1="{yq}" x2="{x1 - 2}" y2="{yq}" stroke="{CALOR}" stroke-width="1.5" stroke-dasharray="3 3"/>')
    p.append(f'<path d="M{x1 - 2},{yq} l-7,-4 v8 z" fill="{CALOR}"/>')
    # eje
    p.append(f'<line x1="{x0}" y1="{y_ej}" x2="{x1}" y2="{y_ej}" stroke="{TINTA}"/>')
    for d in range(d0, d1 + 1):
        x = lg(10 ** d)
        p.append(f'<line x1="{x:.1f}" y1="{y_ej}" x2="{x:.1f}" y2="{y_ej + (6 if d % 3 == 0 else 3)}" stroke="{TINTA}"/>')
    for d, lab in ((-12, "1 ps"), (-9, "1 ns"), (-6, "1 µs"), (-3, "1 ms"), (0, "1 s"), (3, "1000 s")):
        p.append(T(lg(10 ** d), y_ej + 20, lab, "t p", "middle"))
    p.append(f'<line x1="20" y1="{H - 46}" x2="{W - 14}" y2="{H - 46}" class="sep"/>')
    p.append(T(W / 2, H - 27, "τ_{th}, τ_{trans} y τ_{quim} comparten la ventana del pulso; el cociente τ_{trans}/τ_{quim} es Da.", "t c", "middle"))
    p.append(T(W / 2, H - 9, "τ_{trans} es el único reloj sin dato (línea punteada).", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


def recortar(poli, a, b, c):
    """Recorta un polígono con el semiplano a·X + b·Y + c ≥ 0 (Sutherland-Hodgman)."""
    f = lambda q: a * q[0] + b * q[1] + c
    sal = []
    for i in range(len(poli)):
        P, Q = poli[i], poli[(i + 1) % len(poli)]
        fp, fq = f(P), f(Q)
        if fp >= 0:
            sal.append(P)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            sal.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return sal


def regimenes():
    H = 430
    p = [inicio(H, "Mapa de regímenes de la piel de reacción: con la difusividad del fundido de Wu y coeficientes de difusión del monómero "
                   "entre 1e-11 y 1e-8 metros cuadrados por segundo, el proceso cruza del control por transporte al control químico.")]
    p.append(T(20, 22, "Régimen de la piel de reacción: Da = (a/D_{v}) ε, con ε = 0.029", "t n"))
    gx0, gx1, gy0, gy1 = 92, 500, 48, 330          # marco del gráfico
    X0, X1, Y0, Y1 = -12, -7, -8.3, -6.4           # log10 D_v y log10 a
    px = lambda X: gx0 + (X - X0) / (X1 - X0) * (gx1 - gx0)
    py = lambda Y: gy1 - (Y - Y0) / (Y1 - Y0) * (gy1 - gy0)
    caja = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
    k10, k01 = math.log10(10 / EPS), math.log10(0.1 / EPS)
    # Da > 10: Y − X − k10 ≥ 0 ; Da < 0.1: X − Y + k01 ≥ 0 ; mixto: entre ambas
    zonas = [(recortar(caja, -1, 1, -k10), ROJO, ".10"),
             (recortar(recortar(caja, 1, -1, k10), -1, 1, -k01), TENUE, ".10"),
             (recortar(caja, 1, -1, k01), VERDE, ".12")]
    for poli, col, op in zonas:
        if poli:
            pts = " ".join(f"{px(X):.1f},{py(Y):.1f}" for X, Y in poli)
            p.append(f'<polygon points="{pts}" fill="{col}" opacity="{op}"/>')
    # líneas Da = 10, 1, 0.1
    for Da, est in ((10, "4 3"), (1, ""), (0.1, "4 3")):
        k = math.log10(Da / EPS)
        Xa, Xb = max(X0, Y0 - k), min(X1, Y1 - k)
        if Xa < Xb:
            dash = f' stroke-dasharray="{est}"' if est else ""
            p.append(f'<line x1="{px(Xa):.1f}" y1="{py(Xa + k):.1f}" x2="{px(Xb):.1f}" y2="{py(Xb + k):.1f}" stroke="{TINTA}" stroke-width="1.2"{dash}/>')
    # región plausible: D_v de 1e-11 a 1e-8, a del fundido de Wu de 1.6e-8 a 1.14e-7
    rx0, rx1 = px(-11), px(-8)
    ry0, ry1 = py(math.log10(1.14e-7)), py(math.log10(1.6e-8))
    p.append(f'<rect x="{rx0:.1f}" y="{ry0:.1f}" width="{rx1 - rx0:.1f}" height="{ry1 - ry0:.1f}" fill="none" stroke="{ACENTO}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    # a del fundido a 1440 K y a del sólido a 298 K
    for a, lab, col in ((aa(1440), "a del fundido, 1440 K", CALOR), (1.093e-7, "a del sólido, 298 K", TENUE)):
        y = py(math.log10(a))
        p.append(f'<line x1="{gx0}" y1="{y:.1f}" x2="{gx1}" y2="{y:.1f}" stroke="{col}" stroke-width="1.3"/>')
        anc = 5.6 * len(lab)
        p.append(f'<rect x="{gx1 - 6 - anc:.1f}" y="{y - 15:.1f}" width="{anc + 4:.1f}" height="13" fill="#ffffff" opacity=".9"/>')
        p.append(T(gx1 - 4, y - 4, lab, "t p", "end"))
    # umbral a 1440 K
    xu = px(math.log10(aa(1440) * EPS))
    p.append(f'<circle cx="{xu:.1f}" cy="{py(math.log10(aa(1440))):.1f}" r="4.5" fill="{CALOR}"/>')
    # rótulos de zona
    p.append(T(px(-11.6), py(-6.62), "control por transporte", "t c n r h"))
    p.append(T(px(-11.6), py(-6.62) + 15, "Da > 10: el monómero se acumula", "t p r h"))
    p.append(T(px(-7.15), py(-8.12), "control químico", "t c n v h", "end"))
    p.append(T(px(-7.15), py(-8.12) + 15, "Da < 0.1: liberación inmediata (Wu)", "t p v h", "end"))
    p.append(T(px(-8.05), py(-6.55), "Da = 1", "t p n h"))
    # ejes
    p.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" fill="none" stroke="{TINTA}"/>')
    for X in range(X0, X1 + 1):
        p.append(f'<line x1="{px(X):.1f}" y1="{gy1}" x2="{px(X):.1f}" y2="{gy1 + 5}" stroke="{TINTA}"/>')
        p.append(T(px(X), gy1 + 19, f"10^{{{X}}}".replace("-", "−"), "t p", "middle"))
    for Y in (-8, -7):
        p.append(f'<line x1="{gx0 - 5}" y1="{py(Y):.1f}" x2="{gx0}" y2="{py(Y):.1f}" stroke="{TINTA}"/>')
        p.append(T(gx0 - 8, py(Y) + 4, f"10^{{{Y}}}".replace("-", "−"), "t p", "end"))
    p.append(T((gx0 + gx1) / 2, gy1 + 38, "D_{v} del C_{2}F_{4} en el fundido [m²/s]", "t c", "middle"))
    p.append(f'<text x="22" y="{(gy0 + gy1) / 2:.1f}" class="t c" text-anchor="middle" transform="rotate(-90 22 {(gy0 + gy1) / 2:.1f})">a [m²/s]</text>')
    p.append(f'<line x1="20" y1="{H - 44}" x2="{W - 14}" y2="{H - 44}" class="sep"/>')
    p.append(T(W / 2, H - 26, "El rectángulo punteado es el dominio plausible: la frontera Da = 1 lo atraviesa,", "t c", "middle"))
    p.append(T(W / 2, H - 9, "de modo que el régimen depende de un dato que no está medido.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


if __name__ == "__main__":
    for nombre, f in (("fisica_relojes.svg", relojes), ("fisica_regimenes.svg", regimenes)):
        with open(os.path.join(AQUI, nombre), "w", encoding="utf-8") as fh:
            fh.write(f())
        print("escrito", nombre)

"""Genera los diagramas de la sección 4 de docs/04_acople.md (SVG fijos, 520 px de ancho).

acople_caminos.svg: los dos caminos para combinar tiempos característicos, en serie y en paralelo.
acople_flujo.svg:   flujo másico que sale frente al tiempo, Wu frente a los dos caminos (datos de simulaciones/acople_tau.csv).
"""
import os, re, csv

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "..", "simulaciones", "acople_tau.csv")
TINTA, TENUE, ACENTO, CALOR, ROJO, VERDE = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a", "#b3261e", "#2c7a4b"
NARANJA = "#d08a1a"
W = 520
ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:12px}}.p{{font-size:11px}}.n{{font-weight:bold}}'
          f'.g{{fill:{TENUE}}}.r{{fill:{ROJO}}}.v{{fill:{VERDE}}}.a{{fill:{ACENTO}}}.sep{{stroke:#dde2ea}}</style>')


def esc(s):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', s)
    return re.sub(r"\^\{([^}]+)\}", r'<tspan baseline-shift="super" font-size="9">\1</tspan>', s)


def T(x, y, s, clase="t", anc="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{clase}" text-anchor="{anc}">{esc(s)}</text>'


def inicio(H, etiqueta):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="{etiqueta}">'
            + ESTILO + '<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{TINTA}"/></marker></defs><rect width="100%" height="100%" fill="#ffffff"/>')


def caja(x, y, w, h, texto, col, sub=None):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" fill-opacity=".12" stroke="{col}"/>',
         T(x + w / 2, y + (h / 2 + 4 if sub is None else h / 2 - 3), texto, "t c n", "middle")]
    if sub:
        s.append(T(x + w / 2, y + h / 2 + 12, sub, "t p g", "middle"))
    return "".join(s)


def flecha(x1, y1, x2, y2, rot=None, dy=-7):
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{TINTA}" stroke-width="1.4" marker-end="url(#fl)"/>'
    if rot:
        s += T((x1 + x2) / 2, (y1 + y2) / 2 + dy, rot, "t c n a", "middle")
    return s


def caminos():
    H = 430
    p = [inicio(H, "Dos caminos para combinar tiempos característicos: en serie se suman los tiempos, en paralelo se suman las frecuencias.")]
    # serie
    p.append(T(20, 24, "En serie: el monómero se genera y después sale", "t n"))
    p.append(caja(20, 40, 116, 46, "polímero", TENUE, "en la piel"))
    p.append(caja(202, 40, 116, 46, "monómero", CALOR, "disuelto, ρ_{v}"))
    p.append(caja(384, 40, 116, 46, "gas", ACENTO, "sale, j_{m}"))
    p.append(flecha(136, 63, 200, 63, "τ_{quim}"))
    p.append(flecha(318, 63, 382, 63, "τ_{trans}"))
    p.append(T(W / 2, 112, "se suman los tiempos:  τ = τ_{quim} + τ_{trans}", "t c", "middle"))
    p.append(T(W / 2, 130, "k_{ef} = 1/(τ_{quim} + τ_{trans}) = k/(1 + Da)", "t c n", "middle"))
    p.append(T(W / 2, 148, "el paso más lento controla; la masa nunca sale más rápido que la reacción", "t p g", "middle"))
    p.append(f'<line x1="20" y1="166" x2="{W - 20}" y2="166" class="sep"/>')
    # paralelo
    p.append(T(20, 190, "En paralelo: dos vías para el mismo paso", "t n"))
    p.append(caja(20, 238, 116, 46, "monómero", CALOR, "disuelto"))
    p.append(caja(384, 238, 116, 46, "gas", ACENTO, "sale"))
    p.append(f'<path d="M136,252 C200,205 320,205 382,252" fill="none" stroke="{TINTA}" stroke-width="1.4" marker-end="url(#fl)"/>')
    p.append(f'<path d="M136,270 C200,317 320,317 382,270" fill="none" stroke="{TINTA}" stroke-width="1.4" marker-end="url(#fl)"/>')
    p.append(T(260, 212, "difusión, τ_{dif} = δ^{2}/D_{v}", "t c n a", "middle"))
    p.append(T(260, 324, "burbujas, τ_{burb}", "t c n a", "middle"))
    p.append(T(W / 2, 352, "se suman las frecuencias:  1/τ = 1/τ_{dif} + 1/τ_{burb}", "t c n", "middle"))
    p.append(T(W / 2, 370, "la vía más rápida controla; otro ejemplo: escisión C–C y C–F en A", "t p g", "middle"))
    p.append(f'<line x1="20" y1="388" x2="{W - 20}" y2="388" class="sep"/>')
    p.append(T(W / 2, 410, "Los dos caminos conviven: paralelo dentro de cada etapa, serie entre etapas.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


def flujo():
    with open(DATOS, encoding="utf-8") as fh:
        filas = list(csv.DictReader(fh))
    col = {k: [float(f[k]) for f in filas] for k in filas[0]}
    H = 400
    p = [inicio(H, "Flujo másico que sale de la superficie frente al tiempo: Wu, camino en serie para tres valores de D_v y camino en paralelo.")]
    p.append(T(20, 22, "Flujo másico que sale, j_{m}(t): Wu frente a los dos caminos", "t n"))
    gx0, gx1, gy0, gy1 = 62, 500, 40, 290
    tmax, ymax = 6.0, 280.0
    px = lambda v: gx0 + v / tmax * (gx1 - gx0)
    py = lambda v: gy1 - min(v, ymax) / ymax * (gy1 - gy0)
    for v in (50, 100, 150, 200, 250):
        p.append(f'<line x1="{gx0}" y1="{py(v):.1f}" x2="{gx1}" y2="{py(v):.1f}" class="sep"/>')
        p.append(T(gx0 - 6, py(v) + 4, str(v), "t p", "end"))
    for v in range(0, 7):
        p.append(f'<line x1="{px(v):.1f}" y1="{gy1}" x2="{px(v):.1f}" y2="{gy1 + 4}" stroke="{TINTA}"/>')
        p.append(T(px(v), gy1 + 17, str(v), "t p", "middle"))
    p.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" fill="none" stroke="{TINTA}"/>')
    p.append(T((gx0 + gx1) / 2, gy1 + 33, "t [µs]", "t c", "middle"))
    p.append(f'<text x="16" y="{(gy0 + gy1) / 2:.1f}" class="t c" text-anchor="middle" transform="rotate(-90 16 {(gy0 + gy1) / 2:.1f})">{esc("j_{m} [kg/(m²·s)]")}</text>')
    curvas = [("wu", TINTA, 2.6, "", "Wu: liberación inmediata"),
              ("serie_1e-09", ACENTO, 1.8, "", "serie, D_{v} = 10^{−9} m²/s (Da ≈ 1.6)"),
              ("serie_1e-10", NARANJA, 1.8, "", "serie, D_{v} = 10^{−10} m²/s (Da ≈ 16)"),
              ("serie_1e-11", ROJO, 1.8, "", "serie, D_{v} = 10^{−11} m²/s (Da ≈ 160)"),
              ("paralelo_1e-09", TENUE, 1.6, ' stroke-dasharray="6 4"', "paralelo, D_{v} = 10^{−9} m²/s")]
    for k, c, w, d, _ in curvas:
        pts = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in zip(col["t_us"], col[k]) if x <= tmax)
        p.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}"{d} stroke-linejoin="round"/>')
    ly = 56
    for k, c, w, d, lab in curvas:
        p.append(f'<line x1="268" y1="{ly - 4}" x2="292" y2="{ly - 4}" stroke="{c}" stroke-width="{w}"{d}/>')
        p.append(T(298, ly, lab, "t p"))
        ly += 17
    p.append(f'<line x1="20" y1="{H - 62}" x2="{W - 14}" y2="{H - 62}" class="sep"/>')
    p.append(T(W / 2, H - 44, "En serie, la masa sale más tarde y con un máximo menor; con D_{v} = 10^{−11} m²/s,", "t c", "middle"))
    p.append(T(W / 2, H - 27, "31 de 80 µg siguen atrapados al resolidificarse. En paralelo, el término 1/τ_{trans}", "t c", "middle"))
    p.append(T(W / 2, H - 10, "retira masa aunque no haya reacción: 1160 µg, un sinsentido para pasos sucesivos.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


if __name__ == "__main__":
    for nombre, f in (("acople_caminos.svg", caminos), ("acople_flujo.svg", flujo)):
        with open(os.path.join(AQUI, nombre), "w", encoding="utf-8") as fh:
            fh.write(f())
        print("escrito", nombre)

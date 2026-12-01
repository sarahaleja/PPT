"""Genera los diagramas de los Pasos 10 y 11 (SVG fijos, 520 px de ancho).

paso10_regimen.svg: régimen de los dos casos de validación frente al del pulso del propulsor.
paso11_inductancia.svg: flujo másico máximo, espesor fundido y masa por pulso frente a la inductancia.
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


def regimen():
    H = 300
    p = [inicio(H, "La validación térmica usa 10 a la 5 W/m² durante 1 s y penetra 0.86 mm sin fundir; el pulso usa 10 a la 9 W/m² durante microsegundos, con capas de nanómetros y fusión.")]
    p.append(T(20, 22, "Lo que ejercita cada caso", "t n"))
    cols = [(200, "validación térmica"), (320, "validación de Kemp"), (440, "pulso del propulsor")]
    for x, c in cols:
        p.append(T(x, 48, c, "t c n", "middle"))
    filas = [("densidad de flujo", ["10^{5} W/m²", "constante", "10^{9} W/m²"]),
             ("duración", ["1 s", "estacionario", "~0.3 µs de ablación"]),
             ("escala espacial", ["0.86 mm", "δ_{r} ≈ nm", "0.3 µm y 3 nm"]),
             ("propiedades", ["constantes", "constantes", "Tabla 2.1, variables"]),
             ("fusión y Stefan", ["no (495 K)", "no", "sí"]),
             ("fronteras móviles", ["no", "régimen fijo", "sí (Ecs. 2.21 a 2.26)"])]
    y = 74
    for nom, vals in filas:
        p.append(T(20, y, nom, "t c"))
        for (x, _), v in zip(cols, vals):
            cl = "t c v" if x == 440 else "t c g"
            p.append(T(x, y, v, cl, "middle"))
        p.append(f'<line x1="20" y1="{y + 9}" x2="{W - 14}" y2="{y + 9}" class="sep"/>')
        y += 28
    p.append(T(W / 2, y + 16, "Ningún caso ejercita a la vez la fusión, las fronteras móviles y la escala nanométrica;", "t c", "middle"))
    p.append(T(W / 2, y + 34, "el régimen estacionario de Kemp requiere a/v^{2} ≈ 4 a 17 µs, más que el pulso.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


def inductancia():
    H = 330
    p = [inicio(H, "Al bajar la inductancia de 44 a 4 nH el flujo másico máximo se multiplica y el fundido adelgaza, pero la masa por pulso de mi reproducción no aumenta.")]
    p.append(T(20, 22, "Inductancia total 4, 24 y 44 nH (ecuaciones impresas)", "t n"))
    bloques = [("flujo másico máximo [kg/(m²·s)]", [585, 290, 217], [1250, 460, 300], 0.13),
               ("espesor fundido máximo [µm]", [1.06, 1.24, 1.52], [1.3, 1.65, 1.85], 80),
               ("masa por pulso [µg]", [109, 120, 143], [None, None, None], 1.0)]
    y = 46
    for tit, mio, wu, k in bloques:
        p.append(T(20, y, tit, "t c n"))
        y += 8
        for L, m, w in zip(["4 nH", "24 nH", "44 nH"], mio, wu):
            p.append(T(20, y + 13, L, "t c"))
            p.append(f'<rect x="80" y="{y}" width="{m * k:.1f}" height="16" fill="{VERDE}" opacity=".8"/>')
            txt = f"{m:g}" + (f"   (Wu: ~{w:g}, lectura visual)" if w else "   (Wu: no reportada)")
            p.append(T(86 + m * k, y + 13, txt, "t c"))
            y += 22
        y += 14
    p.append(T(W / 2, H - 10, "El pulso es más intenso pero más corto: la masa total no crece al bajar L.", "t c n", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso10_regimen", regimen), ("paso11_inductancia", inductancia)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")

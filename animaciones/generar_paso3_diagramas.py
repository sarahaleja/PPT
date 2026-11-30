"""Genera los dos diagramas del Paso 3 como SVG fijos (se ven igual en GitHub y en la página).

paso3_convencion.svg: las dos convenciones del eje que mezclan las Ecs. 2.1–2.4 de Wu et al. (2025).
paso3_energia.svg: la energía del arco entra dos veces, por la superficie (Ec. 2.4) y en volumen (Ec. 2.3).
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
TINTA, TENUE, ACENTO, CALOR = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a"

ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:11.5px}}.n{{font-weight:bold}}.g{{fill:{TENUE}}}'
          f'.eje{{stroke:{TINTA};stroke-width:1.4;fill:none}}.borde{{fill:none;stroke:{TINTA};stroke-width:1.5}}'
          f'.calor{{stroke:{CALOR};stroke-width:2.5}}.acento{{stroke:{ACENTO};stroke-width:2.5}}.fino{{stroke:{CALOR};stroke-width:1.5;opacity:.75}}'
          f'.sep{{stroke:#dde2ea}}</style>')


def sub(t):
    return re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', t)


def defs():
    return ('<defs>'
            f'<marker id="pt" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{TINTA}"/></marker>'
            f'<marker id="pc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{CALOR}"/></marker>'
            f'<marker id="pa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ACENTO}"/></marker>'
            '<linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#e8ecf2"/><stop offset=".7" stop-color="#f0c478"/><stop offset="1" stop-color="#c8442a"/></linearGradient>'
            '</defs>' + ESTILO + '<rect width="100%" height="100%" fill="#ffffff"/>')


def texto(x, y, s, clase="t", anc="start"):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" class="{clase}" text-anchor="{anc}">{sub(s)}</text>'


def convencion():
    W, H = 780, 380
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="Dos convenciones del eje: '
         'con x desde la cola, el calor entra en la superficie como +k dT/dx; con la profundidad z desde la superficie, entra como −k dT/dz. '
         'Las ecuaciones de Wu mezclan las dos.">', defs()]
    bloques = [
        (30, "Eje x desde la cola (Figs. 2.2–2.4)", "x", "der",
         ["∂T/∂x > 0 cerca de la superficie", "calor que entra en x = s:  +k ∂T/∂x"],
         "La usan: Ecs. 2.2 y 2.3"),
        (205, "Eje de profundidad desde la superficie (Arai; Gatsonis et al.)", "z = s − x", "izq",
         ["∂T/∂z < 0 cerca de la superficie", "calor que entra en z = 0:  −k ∂T/∂z"],
         "La usan: Ecs. 2.1, 2.4, 2.10 y 2.11–2.12"),
    ]
    for y, titulo, eje, sentido, lineas, usan in bloques:
        bx0, bx1, by0, by1 = 40, 400, y + 34, y + 94
        p.append(texto(40, y + 18, titulo, "t n"))
        p.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" fill="url(#gr)"/>')
        p.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" class="borde"/>')
        p.append(texto(bx0 + 8, by0 + 20, "cola", "t c"))
        p.append(texto(bx1 - 8, by0 + 20, "superficie", "t c", "end"))
        for yy in (by0 + 20, by0 + 40):
            p.append(f'<line x1="{bx1 + 46}" y1="{yy}" x2="{bx1 + 8}" y2="{yy}" class="calor" marker-end="url(#pc)"/>')
        p.append(texto(bx1 + 54, by0 + 34, "arco", "t c"))
        ya = by1 + 22
        if sentido == "der":
            p.append(f'<line x1="{bx0}" y1="{ya}" x2="{bx1 + 10}" y2="{ya}" class="eje" marker-end="url(#pt)"/>')
            p.append(texto(bx1 + 16, ya + 4, eje, "t n"))
            p.append(texto(bx0, ya + 18, "0", "t c", "middle"))
            p.append(texto(bx1, ya + 18, "s", "t c", "middle"))
        else:
            p.append(f'<line x1="{bx1}" y1="{ya}" x2="{bx0}" y2="{ya}" class="eje" marker-end="url(#pt)"/>')
            p.append(texto(bx0, ya + 18, eje, "t n"))
            p.append(texto(bx1, ya + 18, "0", "t c", "middle"))
        # calor dentro del material: siempre hacia la cola
        p.append(f'<line x1="{bx1 - 30}" y1="{by1 - 14}" x2="{bx1 - 130}" y2="{by1 - 14}" class="acento" marker-end="url(#pa)"/>')
        p.append(texto(bx1 - 136, by1 - 10, "el calor fluye hacia la cola", "t c", "end"))
        for k, l in enumerate(lineas):
            p.append(texto(480, y + 52 + 20 * k, l, "t"))
        p.append(texto(480, y + 112, usan, "t c g"))
    p.append(f'<line x1="30" y1="190" x2="{W - 30}" y2="190" class="sep"/>')
    p.append('</svg>')
    return "".join(p)


def energia():
    W, H = 780, 300
    bx0, bx1, by0, by1 = 60, 520, 90, 190
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="La energía del arco entra dos veces: '
         'como flujo en la superficie (Ec. 2.4) y como fuente absorbida en volumen dentro de la barra (Ec. 2.3).">', defs()]
    p.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" fill="#e8ecf2"/>')
    p.append(f'<rect x="{bx0}" y="{by0}" width="{bx1 - bx0}" height="{by1 - by0}" class="borde"/>')
    p.append(texto(bx0 + 10, by0 + 20, "PTFE sólido", "t c"))
    # flujo superficial (Ec. 2.4)
    for yy in (by0 + 25, by0 + 50, by0 + 75):
        p.append(f'<line x1="{bx1 + 60}" y1="{yy}" x2="{bx1 + 8}" y2="{yy}" class="calor" marker-end="url(#pc)"/>')
    p.append(texto(bx1 + 70, by0 + 30, "Ec. 2.4: entra (1 − R_{r}) I_{0}", "t n"))
    p.append(texto(bx1 + 70, by0 + 48, "por la superficie", "t c g"))
    # absorción en volumen (Ec. 2.3): flechas que se debilitan hacia la cola
    for k, x in enumerate(range(bx1 - 30, bx0 + 20, -60)):
        op = max(.15, 1 - .12 * k)
        p.append(f'<line x1="{x}" y1="{by1 - 22}" x2="{x - 34}" y2="{by1 - 22}" class="fino" marker-end="url(#pc)" opacity="{op:.2f}"/>')
    p.append(texto((bx0 + bx1) / 2, by1 + 26, "Ec. 2.3: la misma (1 − R_{r}) I_{0} se absorbe además en volumen,  α (1 − R_{r}) I_{0} e^{−α(s−x)}", "t c", "middle"))
    # llave: contada dos veces
    p.append(f'<path d="M{bx0},{by0 - 14} L{bx0},{by0 - 22} L{bx1 + 60},{by0 - 22} L{bx1 + 60},{by0 - 14}" class="eje"/>')
    p.append(texto((bx0 + bx1 + 60) / 2, by0 - 30, "la energía que se absorbe en volumen ya estaba contada en la superficie", "t n", "middle"))
    p.append(texto((bx0 + bx1) / 2, by1 + 52, "fracción contada dos veces en una barra de largo L:  1 − e^{−αL}", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p).replace("e^{−α(s−x)}", 'e<tspan baseline-shift="super" font-size="9">−α(s−x)</tspan>').replace(
        "e^{−αL}", 'e<tspan baseline-shift="super" font-size="9">−αL</tspan>')


open(os.path.join(AQUI, "paso3_convencion.svg"), "w", encoding="utf-8").write(convencion())
open(os.path.join(AQUI, "paso3_energia.svg"), "w", encoding="utf-8").write(energia())
print("ok")

"""Genera los diagramas del Paso 5 (SVG fijos, 520 px de ancho).

paso5_error_interfaz.svg: balance de energía del pulso cuando la condición de Stefan incluye el término (1 - R_r) I(s_m).
paso5_frente.svg: espesor fundido máximo de la Fig. 2.10 frente a la cota analítica y a mis simulaciones.
paso5_error_recesion.svg: posiciones de la superficie y de la interfaz según la Ec. 2.13 y según la forma corregida.
Los números provienen de simulaciones/ablacion_wu.py (ver el notebook del Paso 5).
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


def interfaz():
    H = 300
    p = [inicio(H, "Con el término de flujo en la interfaz, el material recibe 1.95 veces la energía que llega del arco: el 100 por ciento por la superficie y el 95 por ciento otra vez en la interfaz.")]
    x0, esc_ = 150, 1.4            # 100 % = 140 px
    p.append(T(20, 22, "Energía del pulso por unidad de área (0 a 50 µs, R_{r} = 0)", "t n"))
    p.append(T(20, 62, "llega del arco", "t"))
    p.append(f'<rect x="{x0}" y="46" width="{100 * esc_}" height="24" fill="{CALOR}" opacity=".85"/>')
    p.append(T(x0 + 100 * esc_ + 6, 63, "1817 J/m² (100 %)", "t n"))
    p.append(T(20, 122, "recibe el material", "t"))
    p.append(T(20, 138, "según la Ec. 2.11", "t c g"))
    p.append(f'<rect x="{x0}" y="110" width="{100 * esc_}" height="24" fill="{CALOR}" opacity=".85"/>')
    p.append(f'<rect x="{x0 + 100 * esc_}" y="110" width="{95 * esc_}" height="24" fill="{ROJO}"/>')
    p.append(T(x0 + 50 * esc_, 154, "superficie, Ec. 2.10", "t c", "middle"))
    p.append(T(x0 + 147 * esc_, 154, "interfaz, Ec. 2.11: +95 %", "t c r", "middle"))
    p.append(T(x0 + 195 * esc_ + 6, 127, "195 %", "t n r"))
    p.append(f'<line x1="20" y1="178" x2="{W - 14}" y2="178" class="sep"/>')
    p.append(T(20, 204, "El flujo que cruza la interfaz es continuo: con α_{a} = 22 m^{-1}", "t c"))
    p.append(T(20, 222, "una capa de 2 µm absorbe 4.4×10^{-5} de él. Sumarlo en s_{m} lo cuenta otra vez.", "t c"))
    p.append(T(W / 2, 256, "El material recibe casi el doble de la energía que llega.", "t n r", "middle"))
    p.append(T(W / 2, 278, "Velocidad de la interfaz en el máximo del flujo: v_{m} ≈ 10 m/s", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


def frente():
    H = 300
    p = [inicio(H, "Espesor fundido máximo: la Fig. 2.10 da 2.15 micrómetros, la cota de conducción pura da 1.25 a 4 microsegundos, mi simulación con la Tabla 2.1 da 0.58 y con el término de flujo en la interfaz da 1.59.")]
    p.append(T(20, 22, "Espesor fundido máximo", "t n"))
    x0, esc_ = 210, 120          # 1 µm = 120 px
    filas = [(58, "Fig. 2.10 (lectura visual)", 2.15, TINTA, "2.15 µm, a ~3.7 µs"),
             (100, "cota sin calor latente, 4 µs", 1.25, TENUE, "1.25 µm"),
             (142, "simulación, Ec. 2.11 sin término", 0.58, VERDE, "0.58 µm, a 6.4 µs"),
             (184, "simulación, Ec. 2.11 impresa", 1.59, ROJO, "1.59 µm, a 3.5 µs")]
    for y, nom, val, col, txt in filas:
        p.append(T(20, y + 15, nom, "t c"))
        p.append(f'<rect x="{x0}" y="{y}" width="{val * esc_ * 0.95}" height="22" fill="{col}" opacity=".8"/>')
        if val < 2:
            p.append(T(x0 + val * esc_ * 0.95 + 6, y + 15, txt, "t c n"))
        else:
            p.append(f'<text x="{x0 + 8}" y="{y + 15}" class="t c n" style="fill:#ffffff">{esc(txt)}</text>')
    p.append(f'<line x1="{x0 + 1.25 * esc_ * 0.95}" y1="50" x2="{x0 + 1.25 * esc_ * 0.95}" y2="214" stroke="{TENUE}" stroke-dasharray="4 3"/>')
    p.append(f'<line x1="20" y1="228" x2="{W - 14}" y2="228" class="sep"/>')
    p.append(T(W / 2, 252, "Con las propiedades de la Tabla 2.1 la fusión no alcanza los 2 µm de la Fig. 2.10;", "t c", "middle"))
    p.append(T(W / 2, 270, "el término de flujo en la interfaz lleva el espesor a ese orden.", "t c", "middle"))
    p.append(T(W / 2, 290, "flujo 0.05 |V_{C} I|/A_{g}, R_{r} = 0", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


def recesion():
    H = 300
    p = [inicio(H, "La Ec. 2.13 resta la recesión de la superficie también a la posición de la interfaz, de modo que el espesor fundido resulta mayor en la recesión acumulada.")]
    p.append(T(20, 22, "Posición de la interfaz: la recesión se resta dos veces", "t n"))
    y0, h = 50, 46
    s0, s, sm_ok, sm_wu = 440, 400, 250, 210

    def tira(y, sm, titulo, cl):
        p.append(T(20, y - 8, titulo, f"t n {cl}"))
        p.append(f'<rect x="40" y="{y}" width="{sm - 40}" height="{h}" fill="#e8ecf2"/>')
        p.append(f'<rect x="{sm}" y="{y}" width="{s - sm}" height="{h}" fill="#f3c9a8"/>')
        p.append(f'<rect x="{s}" y="{y}" width="{s0 - s}" height="{h}" fill="none" stroke="{TENUE}" stroke-dasharray="4 3"/>')
        p.append(f'<rect x="40" y="{y}" width="{s - 40}" height="{h}" class="borde"/>')
        p.append(T(sm, y + h + 16, "s_{m}", f"t c n {cl}", "middle"))
        p.append(T(s, y + h + 16, "s", "t c", "middle"))
        p.append(T(s0, y + h + 16, "s_{0}", "t c g", "middle"))

    tira(y0, sm_ok, "Forma corregida: s_{m} = s_{0} − ∫v_{m} dt", "v")
    p.append(f'<line x1="{s0}" y1="{y0 + h / 2}" x2="{sm_ok + 4}" y2="{y0 + h / 2}" stroke="{VERDE}" stroke-width="1.5" marker-end="url(#m-t)"/>')
    p.append(T((s0 + sm_ok) / 2, y0 + h / 2 - 5, "∫v_{m} dt", "t c", "middle"))
    y1 = y0 + 116
    tira(y1, sm_wu, "Ec. 2.13: s_{m} = s − ∫v_{m} dt", "r")
    p.append(f'<line x1="{s}" y1="{y1 + h / 2}" x2="{sm_wu + 4}" y2="{y1 + h / 2}" stroke="{ROJO}" stroke-width="1.5" marker-end="url(#m-r)"/>')
    p.append(T((s + sm_wu) / 2, y1 + h / 2 - 5, "∫v_{m} dt", "t c", "middle"))
    p.append(f'<line x1="20" y1="{y1 + h + 30}" x2="{W - 14}" y2="{y1 + h + 30}" class="sep"/>')
    p.append(T(W / 2, y1 + h + 52, "La interfaz queda desplazada en Δs = s_{0} − s: el espesor fundido crece en Δs.", "t c n", "middle"))
    p.append(T(W / 2, y1 + h + 72, "s_{0}: posición de la superficie al empezar la fusión (escala exagerada)", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso5_error_interfaz", interfaz), ("paso5_frente", frente), ("paso5_error_recesion", recesion)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")

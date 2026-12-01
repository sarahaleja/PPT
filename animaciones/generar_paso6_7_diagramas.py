"""Genera los diagramas de los Pasos 6 y 7 (SVG fijos, 520 px de ancho).

paso6_masa.svg: masa ablacionada por pulso y recesión inferidas de las Figs. 2.8 y 2.10 frente a mis simulaciones.
paso7_retardo.svg: tiempo característico de la despolimerización (Tabla 2.1) frente a la duración del enfriamiento.
"""
import os, re, math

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


def masa():
    H = 250
    p = [inicio(H, "Masa por pulso: unos 37 microgramos según las Figs. 2.8 y 2.10, 80 microgramos en mi simulación sin el término de flujo en la interfaz y 152 con él.")]
    p.append(T(20, 22, "Masa ablacionada por pulso (área expuesta 6.75 cm²)", "t n"))
    x0, k = 230, 1.6            # 1 µg = 1.6 px
    filas = [(48, "Figs. 2.8 y 2.10 (lectura visual)", 37, TINTA, "~37 µg; Δs ≈ 0.03 µm"),
             (92, "simulación, Ec. 2.11 corregida", 80, VERDE, "80 µg; Δs = 0.06 µm"),
             (136, "simulación, Ecs. 2.10 y 2.11 impresas", 152, ROJO, "152 µg; Δs = 0.12 µm")]
    for y, nom, val, col, txt in filas:
        p.append(T(20, y + 15, nom, "t c"))
        p.append(f'<rect x="{x0}" y="{y}" width="{val * k}" height="22" fill="{col}" opacity=".8"/>')
        p.append(T(x0 + 6, y + 40, txt, "t c n"))
    p.append(f'<line x1="20" y1="196" x2="{W - 14}" y2="196" class="sep"/>')
    p.append(T(W / 2, 218, "Las dos figuras de Wu et al. son coherentes entre sí (Ec. 2.14, ρ_{ref} = 1933 kg/m³);", "t c", "middle"))
    p.append(T(W / 2, 238, "mis simulaciones con R_{r} = 0 dan de 2 a 4 veces su masa.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


def retardo():
    H = 290
    p = [inicio(H, "El tiempo característico de la despolimerización pasa de 10 microsegundos a 1250 K a dos millones de segundos a 700 K; el enfriamiento dura unos 30 microsegundos.")]
    p.append(T(20, 22, "Tiempo de reacción τ = 1/(A_{p} e^{−B_{p}/T}) frente al enfriamiento", "t n"))
    x0, x1 = 120, 500                      # eje logarítmico de 1e-7 a 1e7 s
    lg = lambda v: x0 + (math.log10(v) + 7) / 14 * (x1 - x0)
    temps = [1440, 1250, 1000, 900, 800, 700]
    y = 50
    for Tk in temps:
        tau = 1 / (3.1e19 * math.exp(-41769 / Tk))
        col = ROJO if tau > 30e-6 else VERDE
        p.append(T(20, y + 13, f"{Tk} K", "t c"))
        p.append(f'<rect x="{x0}" y="{y}" width="{lg(tau) - x0}" height="18" fill="{col}" opacity=".75"/>')
        txt = f"{tau:.1e} s".replace("e-0", "e-").replace("e+0", "e+")
        m, e = txt.split("e"); txt = f"{m}×10^{{{int(e.split()[0])}}} s"
        p.append(T(min(lg(tau) + 6, x1 - 70), y + 13, txt, "t c n"))
        y += 30
    xe = lg(30e-6)
    p.append(f'<line x1="{xe}" y1="44" x2="{xe}" y2="{y}" stroke="{ACENTO}" stroke-width="2" stroke-dasharray="5 3"/>')
    p.append(T(xe + 4, y + 14, "30 µs: duración del enfriamiento", "t c a"))
    p.append(f'<line x1="20" y1="{y + 30}" x2="{W - 14}" y2="{y + 30}" class="sep"/>')
    p.append(T(W / 2, y + 52, "Por debajo de unos 1000 K la reacción es demasiado lenta para ablacionar masa;", "t c", "middle"))
    p.append(T(W / 2, y + 70, "a 700 K, la temperatura superficial a 15 µs, τ es de 2.6×10^{6} s.", "t c", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso6_masa", masa), ("paso7_retardo", retardo)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")

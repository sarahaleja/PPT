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


def caminos_animado():
    """Fragmento que reemplaza acople_caminos.svg: partículas que recorren los dos caminos con esperas exponenciales."""
    svg = caminos().replace('<svg viewBox', '<svg class="ac2-svg" viewBox', 1).replace('id="fl"', 'id="ac2-fl"').replace('url(#fl)', 'url(#ac2-fl)')
    svg = svg.replace('</svg>', '<g id="ac2-capa"></g></svg>')
    css = ('<style>.ac2{display:flex;flex-direction:column;gap:8px;margin:4px 0}.ac2-svg{width:100%;height:auto;border:1px solid var(--linea,#dde2ea);'
           'border-radius:6px}.ac2 figcaption,.ac2-med{font-size:.85rem;color:var(--tenue,#5b6575)}.ac2-med b{color:var(--tinta,#1b2330)}'
           '.ac2-ctrl button{font:inherit;font-size:.85rem;color:var(--acento,#1f4f9a);background:var(--hoja,#fff);border:1px solid var(--acento,#1f4f9a);'
           'border-radius:4px;padding:4px 12px;cursor:pointer}</style>')
    med = ('<div class="ac2-med" id="ac2-serie"></div><div class="ac2-med" id="ac2-par"></div>'
           '<div class="ac2-ctrl"><button id="ac2-play">Pausar</button></div>')
    cap = ('<figcaption>Cada punto es una molécula. Las esperas son aleatorias, con distribución exponencial de media τ; los tiempos son de la '
           'animación, en segundos, no del PTFE. En serie, la espera total es la suma de las dos; en paralelo, la molécula sale por la vía '
           'que termina primero.</figcaption>')
    js = """<script>
(function () {
  const svg = document.querySelector(".ac2-svg"); if (!svg) return;
  const NS = "http://www.w3.org/2000/svg", capa = document.getElementById("ac2-capa");
  const TQ = 1.2, TT = 1.8, TD = 2.4, TB = 1.2;          // medias de las esperas, s de animación
  const VEL = 140;                                       // px/s en los tramos de viaje
  const expo = m => -m * Math.log(1 - Math.random());
  const bez = (p, u) => { const v = 1 - u; return [v*v*v*p[0] + 3*v*v*u*p[2] + 3*v*u*u*p[4] + u*u*u*p[6], v*v*v*p[1] + 3*v*v*u*p[3] + 3*v*u*u*p[5] + u*u*u*p[7]]; };
  const ARR = [136, 252, 200, 205, 320, 205, 382, 252], ABA = [136, 270, 200, 317, 320, 317, 382, 270];
  let mol = [], corriendo = !window.matchMedia("(prefers-reduced-motion: reduce)").matches, previo = null, reloj = 0;
  const est = { s: [], p: [], dif: 0, n: 0 };
  function circulo(col) { const c = document.createElementNS(NS, "circle"); c.setAttribute("r", 4); c.setAttribute("fill", col);
    c.setAttribute("stroke", "#fff"); c.setAttribute("stroke-width", "1"); capa.appendChild(c); return c; }
  function nueva() {
    // serie: espera en el polímero, viaja, espera en el monómero, viaja al gas
    const a = expo(TQ), b = expo(TT);
    mol.push({ tipo: "s", c: circulo("#c8442a"), t: 0, a, b, y: 52 + Math.random() * 22, x0: 30 + Math.random() * 90, x1: 212 + Math.random() * 90 });
    // paralelo: dos relojes compiten; gana el menor
    const d = expo(TD), u = expo(TB), via = d < u ? "dif" : "burb";
    mol.push({ tipo: "p", c: circulo(via === "dif" ? "#1f4f9a" : "#b3261e"), t: 0, w: Math.min(d, u), via, y: 250 + Math.random() * 24, x0: 30 + Math.random() * 90 });
  }
  const T1 = 70 / VEL, T2 = 70 / VEL, TC = 260 / VEL;  // duración de los viajes
  function mover(m, dt) {
    m.t += dt; let x, y;
    if (m.tipo === "s") {
      const f1 = m.a, f2 = f1 + T1, f3 = f2 + m.b, f4 = f3 + T2;
      if (m.t < f1) { x = m.x0; y = m.y; m.c.setAttribute("opacity", .9); }
      else if (m.t < f2) { const u = (m.t - f1) / T1; x = 136 + 66 * u; y = 63; m.c.setAttribute("fill", "#d08a1a"); }
      else if (m.t < f3) { x = m.x1; y = m.y; }
      else if (m.t < f4) { const u = (m.t - f3) / T2; x = 318 + 66 * u; y = 63; m.c.setAttribute("fill", "#1f4f9a"); }
      else { est.s.push(m.a + m.b); return false; }
    } else {
      if (m.t < m.w) { x = m.x0; y = m.y; }
      else if (m.t < m.w + TC) { [x, y] = bez(m.via === "dif" ? ARR : ABA, (m.t - m.w) / TC); }
      else { est.p.push(m.w); est.n++; if (m.via === "dif") est.dif++; return false; }
    }
    m.c.setAttribute("cx", x.toFixed(1)); m.c.setAttribute("cy", y.toFixed(1)); return true;
  }
  const prom = v => v.length ? v.reduce((a, b) => a + b, 0) / v.length : 0;
  function lecturas() {
    if (est.s.length > 400) est.s = est.s.slice(-400); if (est.p.length > 400) est.p = est.p.slice(-400);
    document.getElementById("ac2-serie").innerHTML = "<b>Serie:</b> espera media medida " + prom(est.s).toFixed(2) +
      " s; teoría τ<sub>quim</sub> + τ<sub>trans</sub> = " + (TQ + TT).toFixed(2) + " s (" + est.s.length + " moléculas).";
    document.getElementById("ac2-par").innerHTML = "<b>Paralelo:</b> espera media medida " + prom(est.p).toFixed(2) +
      " s; teoría 1/(1/τ<sub>dif</sub> + 1/τ<sub>burb</sub>) = " + (1 / (1 / TD + 1 / TB)).toFixed(2) + " s; por difusión " +
      (est.n ? Math.round(100 * est.dif / est.n) : 0) + " % (teoría " + Math.round(100 * TB / (TD + TB)) + " %).";
  }
  function paso(ts) {
    const dt = previo === null ? 0 : Math.min(0.05, (ts - previo) / 1000); previo = ts;
    if (corriendo) {
      reloj += dt; if (reloj > 0.45) { reloj = 0; nueva(); }
      mol = mol.filter(m => { const vivo = mover(m, dt); if (!vivo) m.c.remove(); return vivo; });
      lecturas();
    }
    requestAnimationFrame(paso);
  }
  const boton = document.getElementById("ac2-play");
  boton.addEventListener("click", () => { corriendo = !corriendo; boton.textContent = corriendo ? "Pausar" : "Reproducir"; });
  boton.textContent = corriendo ? "Pausar" : "Reproducir";
  if (!corriendo) { for (let k = 0; k < 14; k++) { nueva(); } mol.forEach(m => mover(m, Math.random() * 3)); }
  lecturas(); requestAnimationFrame(paso);
})();
</script>"""
    return css + '<figure class="ac2">' + svg + med + cap + "</figure>" + js


if __name__ == "__main__":
    for nombre, f in (("acople_caminos.svg", caminos), ("acople_flujo.svg", flujo)):
        with open(os.path.join(AQUI, nombre), "w", encoding="utf-8") as fh:
            fh.write(f())
        print("escrito", nombre)


def flujo_animado():
    """Fragmento interactivo que reemplaza acople_flujo.svg en la página: el flujo que sale avanza en el tiempo, la piel
    muestra la reacción y el monómero disuelto, y las partículas de gas salen al ritmo de j_m."""
    import json
    with open(DATOS, encoding="utf-8") as fh:
        filas = list(csv.DictReader(fh))
    col = {k: [float(f[k]) for f in filas] for k in filas[0]}
    t = col["t_us"]
    area = 6.75e-4

    def acumulada(serie):                                 # masa liberada hasta cada instante, µg
        a, s = [0.0], 0.0
        for n in range(1, len(t)):
            s += 0.5 * (serie[n] + serie[n - 1]) * (t[n] - t[n - 1]) * 1e-6 * area * 1e9
            a.append(s)
        return a

    r3 = lambda v: [float(f"{x:.4g}") for x in v]
    datos = {"t": r3(t), "wu": r3(col["wu"]), "cwu": r3(acumulada(col["wu"])), "s": {}}
    for D in ("1e-08", "1e-09", "1e-10", "1e-11"):
        datos["s"][D] = {c: r3(col[f"{c}_{D}"]) for c in ("serie", "compacta", "paralelo", "theta")}
        for c in ("serie", "compacta", "paralelo"):
            datos["s"][D]["c" + c] = r3(acumulada(col[f"{c}_{D}"]))
    gx0, gx1, gy0, gy1, tmax, ymax = 62, 500, 44, 236, 6.0, 260.0
    px = lambda v: gx0 + v / tmax * (gx1 - gx0)
    py = lambda v: gy1 - min(v, ymax) / ymax * (gy1 - gy0)
    s = [f'<svg class="ac1-svg" viewBox="0 0 {W} 470" role="img" xmlns="http://www.w3.org/2000/svg" '
         'aria-label="Animación del acople: el flujo másico que sale de la superficie avanza en el tiempo para el camino y el coeficiente de '
         'difusión elegidos; la piel de reacción muestra la reacción y el monómero disuelto, y las partículas de gas salen al ritmo del flujo.">',
         ESTILO, '<rect width="100%" height="100%" fill="#ffffff"/>',
         T(20, 22, "Flujo másico que sale, j_{m}(t), y estado de la piel de reacción", "t n")]
    for v in (50, 100, 150, 200, 250):
        s.append(f'<line x1="{gx0}" y1="{py(v):.1f}" x2="{gx1}" y2="{py(v):.1f}" class="sep"/>')
        s.append(T(gx0 - 6, py(v) + 4, str(v), "t p", "end"))
    for v in range(0, 7):
        s.append(f'<line x1="{px(v):.1f}" y1="{gy1}" x2="{px(v):.1f}" y2="{gy1 + 4}" stroke="{TINTA}"/>')
        s.append(T(px(v), gy1 + 16, str(v), "t p", "middle"))
    s.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1 - gx0}" height="{gy1 - gy0}" fill="none" stroke="{TINTA}"/>')
    s.append(T((gx0 + gx1) / 2, gy1 + 31, "t [µs]", "t c", "middle"))
    s.append(f'<text x="16" y="{(gy0 + gy1) / 2:.1f}" class="t c" text-anchor="middle" '
             f'transform="rotate(-90 16 {(gy0 + gy1) / 2:.1f})">{esc("j_{m} [kg/(m²·s)]")}</text>')
    pts = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in zip(t, col["wu"]))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{TINTA}" stroke-width="1.6" opacity=".35"/>')
    s.append(T(px(0.95), py(160), "Wu", "t p g"))
    s.append('<polyline id="ac1-curva" fill="none" stroke-width="2.4" stroke-linejoin="round"/>')
    s.append(f'<line id="ac1-cursor" y1="{gy0}" y2="{gy1}" stroke="{TENUE}" stroke-dasharray="3 3"/>')
    s.append('<circle id="ac1-punto" r="4.5"/>')
    s.append(T(gx1 - 6, gy0 + 16, "", "t p g").replace("<text ", '<text id="ac1-escala" ', 1))
    # piel de reacción
    yp, hp = 296, 64
    s.append(T(20, yp - 12, "Piel de reacción", "t c n"))
    s.append(f'<defs><linearGradient id="ac1-pol" x1="0" x2="1"><stop offset="0" stop-color="#eef1f5"/><stop offset="1" stop-color="#dfe4ec"/></linearGradient></defs>')
    s.append(f'<rect x="20" y="{yp}" width="300" height="{hp}" fill="url(#ac1-pol)" stroke="{TENUE}" stroke-opacity=".4"/>')
    s.append(T(30, yp + hp / 2 + 4, "polímero", "t p g"))
    s.append(f'<rect id="ac1-piel" x="230" y="{yp}" width="90" height="{hp}" fill="{CALOR}" fill-opacity="0"/>')
    s.append(f'<g id="ac1-burbujas"></g><g id="ac1-gas"></g>')
    s.append(f'<line x1="320" y1="{yp - 6}" x2="320" y2="{yp + hp + 6}" stroke="{TINTA}" stroke-width="2"/>')
    s.append(T(320, yp - 10, "superficie", "t p g", "middle"))
    s.append(T(275, yp + hp + 20, "piel, δ ≈ 11 nm", "t p g", "middle"))
    s.append(T(420, yp + hp + 20, "gas que sale", "t p g", "middle"))
    # indicador de monómero disuelto
    s.append(T(20, 404, "monómero disuelto, ρ_{v}/ρ_{a}", "t p"))
    s.append(f'<rect x="190" y="394" width="200" height="12" rx="3" fill="#eef1f5" stroke="{TENUE}" stroke-opacity=".5"/>')
    s.append(f'<rect id="ac1-nivel" x="190" y="394" width="0" height="12" rx="3" fill="{CALOR}"/>')
    s.append(f'<line x1="{190 + 200 / 8:.1f}" y1="390" x2="{190 + 200 / 8:.1f}" y2="410" stroke="{TINTA}" stroke-dasharray="2 2"/>')
    s.append(T(190 + 200 / 8, 422, "1", "t p g", "middle"))
    s.append(T(396, 404, "", "t p n").replace("<text ", '<text id="ac1-theta" ', 1))
    # lecturas
    for i, idt in enumerate(("ac1-l1", "ac1-l2", "ac1-l3")):
        s.append(T(20 + i * 168, 452, "", "t c").replace("<text ", f'<text id="{idt}" ', 1))
    s.append('</svg>')
    css = ('<style>.ac1{display:flex;flex-direction:column;gap:8px;margin:4px 0}.ac1-svg{width:100%;height:auto;border:1px solid var(--linea,#dde2ea);'
           'border-radius:6px}.ac1 figcaption{font-size:.85rem;color:var(--tenue,#5b6575)}.ac1-ctrl{display:flex;flex-wrap:wrap;gap:6px;align-items:center;'
           'font-size:.82rem;color:var(--tenue,#5b6575)}.ac1-ctrl button{font:inherit;font-size:.8rem;color:var(--acento,#1f4f9a);background:var(--hoja,#fff);'
           'border:1px solid var(--acento,#1f4f9a);border-radius:4px;padding:3px 9px;cursor:pointer}.ac1-ctrl button[aria-pressed="true"]{background:var(--acento,#1f4f9a);'
           'color:#fff}.ac1-ctrl input[type=range]{flex:1;min-width:140px}.ac1-ctrl span{margin-right:2px}.ac1-desc{margin:0 0 4px;font-size:.84rem;color:var(--tinta,#1b2330);background:var(--acento-suave,#eaf0f9);border-radius:4px;padding:6px 10px}</style>')
    ctrl = ('<div class="ac1-ctrl"><span>Cómo sale el monómero:</span>'
            '<button data-c="serie" aria-pressed="true">Serie: se forma y después sale</button>'
            '<button data-c="compacta" aria-pressed="false">Serie compacta: A/(1+Da)</button>'
            '<button data-c="paralelo" aria-pressed="false">Paralelo: 1/τ = 1/τ<sub>quim</sub> + 1/τ<sub>trans</sub></button></div>'
            '<p class="ac1-desc" id="ac1-dc"></p>'
            '<div class="ac1-ctrl"><span>Difusión del monómero, D<sub>v</sub> [m²/s]:</span>'
            '<button data-d="1e-08" aria-pressed="false">10<sup>−8</sup> muy rápida</button>'
            '<button data-d="1e-09" aria-pressed="false">10<sup>−9</sup> rápida</button>'
            '<button data-d="1e-10" aria-pressed="true">10<sup>−10</sup> lenta</button>'
            '<button data-d="1e-11" aria-pressed="false">10<sup>−11</sup> muy lenta</button></div>'
            '<p class="ac1-desc" id="ac1-dd"></p>'
            '<div class="ac1-ctrl"><button id="ac1-play">Pausar</button><span>Tiempo:</span>'
            '<input id="ac1-t" type="range" min="0" max="1000" value="0" aria-label="Tiempo"></div>')
    js = """<script>
(function () {
  const D = __DATOS__, svg = document.querySelector(".ac1-svg"); if (!svg) return;
  const NS = "http://www.w3.org/2000/svg", GX0 = __GX0__, GX1 = __GX1__, GY0 = __GY0__, GY1 = __GY1__, TMAX = 6, YMAX = __YMAX__;
  const COL = { serie: "#1f4f9a", compacta: "#d08a1a", paralelo: "#5b6575" };
  const px = v => GX0 + v / TMAX * (GX1 - GX0), py = v => GY1 - Math.min(v, YMAX) / YMAX * (GY1 - GY0);
  const $ = id => document.getElementById(id);
  let camino = "serie", dv = "1e-10", u = 0, corriendo = !window.matchMedia("(prefers-reduced-motion: reduce)").matches, previo = null, acum = 0;
  let gas = [];
  const fmt = (v, n) => v.toFixed(n).replace(".", ".");
  function indice(tt) { let lo = 0, hi = D.t.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (D.t[m] <= tt) lo = m; else hi = m; } return lo; }
  function dibujar() {
    const tt = u * TMAX, i = indice(tt), S = D.s[dv], y = S[camino], col = COL[camino];
    let pts = []; for (let k = 0; k <= i; k++) pts.push(px(D.t[k]).toFixed(1) + "," + py(y[k]).toFixed(1));
    const c = $("ac1-curva"); c.setAttribute("points", pts.join(" ")); c.setAttribute("stroke", col);
    $("ac1-cursor").setAttribute("x1", px(tt)); $("ac1-cursor").setAttribute("x2", px(tt));
    const p = $("ac1-punto"); p.setAttribute("cx", px(D.t[i])); p.setAttribute("cy", py(y[i])); p.setAttribute("fill", col);
    $("ac1-escala").textContent = Math.max(...y) > YMAX ? "la curva sale de la escala: máximo " + Math.round(Math.max(...y)) + " kg/(m²·s)" : "";
    // la piel brilla con la reacción (generación de Wu) y el indicador muestra el monómero disuelto
    $("ac1-piel").setAttribute("fill-opacity", (0.08 + 0.6 * Math.min(1, D.wu[i] / 156)).toFixed(2));
    const th = S.theta[i], bur = $("ac1-burbujas");
    if (camino === "serie") {
      $("ac1-nivel").setAttribute("width", (200 * Math.min(th, 8) / 8).toFixed(1));
      $("ac1-theta").textContent = fmt(th, 2) + (th > 1 ? "  sobresaturado" : "");
    } else { $("ac1-nivel").setAttribute("width", 0); $("ac1-theta").textContent = "no aplica"; }
    const nb = camino === "serie" && th > 1 ? Math.min(12, Math.round(2 * th)) : 0;
    while (bur.childNodes.length < nb) { const b = document.createElementNS(NS, "circle"); b.setAttribute("fill", "none"); b.setAttribute("stroke", "#b3261e");
      b.setAttribute("cx", 236 + Math.random() * 78); b.setAttribute("cy", 302 + Math.random() * 52); b.setAttribute("r", 2 + Math.random() * 3); bur.appendChild(b); }
    while (bur.childNodes.length > nb) bur.removeChild(bur.lastChild);
    $("ac1-l1").textContent = "t = " + fmt(tt, 2) + " µs";
    $("ac1-l2").textContent = "liberada: " + fmt(S["c" + camino][i], 1) + " µg (Wu " + fmt(D.cwu[i], 1) + ")";
    const extra = camino === "compacta" ? "sin contar: " + fmt(D.cwu[i] - S.ccompacta[i], 1) + " µg"
                : camino === "paralelo" ? "sin reacción: " + fmt(S.cparalelo[i] - D.cwu[i], 1) + " µg"
                : "j_m = " + fmt(y[i], 1) + " kg/(m²·s)";
    $("ac1-l3").textContent = extra;
    $("ac1-t").value = Math.round(u * 1000);
    return y[i];
  }
  function emitir(j, dt) {
    acum += Math.min(j, 400) / 156 * 40 * dt;
    while (acum >= 1) { acum -= 1; const g = document.createElementNS(NS, "circle"); g.setAttribute("r", 2.6); g.setAttribute("fill", COL[camino]);
      $("ac1-gas").appendChild(g); gas.push({ g, x: 322, y: 300 + Math.random() * 56, v: 60 + Math.random() * 50 }); }
    gas = gas.filter(q => { q.x += q.v * dt; q.g.setAttribute("cx", q.x.toFixed(1)); q.g.setAttribute("cy", q.y.toFixed(1));
      if (q.x > 512) { q.g.remove(); return false; } return true; });
  }
  function paso(ts) {
    const dt = previo === null ? 0 : Math.min(0.05, (ts - previo) / 1000); previo = ts;
    if (corriendo) { u += dt / 9; if (u > 1) { u = 0; } }
    const j = dibujar(); emitir(corriendo ? j : 0, dt);
    requestAnimationFrame(paso);
  }
  const DESC_C = {
    serie: "Serie, integral de memoria: el enlace se rompe, el monómero queda disuelto en la piel y sale después por difusión. Se suman los tiempos, τ = τ<sub>quim</sub> + τ<sub>trans</sub>. No se pierde masa: sale la misma que en Wu, pero más tarde.",
    compacta: "Serie, forma compacta: se usa directamente A<sub>ef</sub> = A<sub>p</sub>/(1+Da) en el flujo másico. Sale menos gas; la fracción Da/(1+Da), el monómero en tránsito, no se cuenta. Hay que decir adónde va esa masa.",
    paralelo: "Paralelo: la fórmula de Coral, 1/τ = 1/τ<sub>quim</sub> + 1/τ<sub>cin</sub>, con τ<sub>cin</sub> = τ<sub>trans</sub>. Se suman las frecuencias, como si el transporte fuera otra salida que no necesita la reacción; por eso sale masa aunque la reacción esté apagada."
  };
  const DESC_D = {
    "1e-08": "D<sub>v</sub> = 10<sup>−8</sup> m²/s: el monómero cruza la piel en 11.5 ns, Da ≈ 0.16. Control químico: igual que Wu.",
    "1e-09": "D<sub>v</sub> = 10<sup>−9</sup> m²/s: cruza la piel en 0.115 µs, Da ≈ 1.6. Régimen mixto: pequeño retraso.",
    "1e-10": "D<sub>v</sub> = 10<sup>−10</sup> m²/s: cruza la piel en 1.15 µs, Da ≈ 16. Control por transporte: el monómero se acumula y sale tarde.",
    "1e-11": "D<sub>v</sub> = 10<sup>−11</sup> m²/s: cruza la piel en 11.5 µs, Da ≈ 160. La piel se sobresatura; al resolidificarse quedan 31 de 80 µg atrapados."
  };
  function describir() { $("ac1-dc").innerHTML = DESC_C[camino]; $("ac1-dd").innerHTML = DESC_D[dv]; }
  document.querySelectorAll(".ac1-ctrl button[data-c]").forEach(b => b.addEventListener("click", () => {
    camino = b.dataset.c; document.querySelectorAll(".ac1-ctrl button[data-c]").forEach(x => x.setAttribute("aria-pressed", x === b)); describir(); dibujar(); }));
  document.querySelectorAll(".ac1-ctrl button[data-d]").forEach(b => b.addEventListener("click", () => {
    dv = b.dataset.d; document.querySelectorAll(".ac1-ctrl button[data-d]").forEach(x => x.setAttribute("aria-pressed", x === b)); describir(); dibujar(); }));
  describir();
  const boton = $("ac1-play");
  boton.addEventListener("click", () => { corriendo = !corriendo; boton.textContent = corriendo ? "Pausar" : "Reproducir"; });
  boton.textContent = corriendo ? "Pausar" : "Reproducir";
  $("ac1-t").addEventListener("input", e => { u = e.target.value / 1000; dibujar(); });
  if (!corriendo) u = 0.35;
  dibujar(); requestAnimationFrame(paso);
})();
</script>"""
    js = (js.replace("__DATOS__", json.dumps(datos, separators=(",", ":"))).replace("__GX0__", str(gx0)).replace("__GX1__", str(gx1))
            .replace("__GY0__", str(gy0)).replace("__GY1__", str(gy1)).replace("__YMAX__", str(ymax)))
    cap = ('<figcaption>Datos de mi reproducción del modelo de Wu (C5 y C6) y de <code>simulaciones/acople_tau.py</code>. '
           'El trazo tenue es Wu. Elige el camino y el coeficiente de difusión; el control deslizante recorre el tiempo.</figcaption>')
    return css + '<figure class="ac1">' + "".join(s) + ctrl + cap + "</figure>" + js


if __name__ == "__main__":
    for nombre, f in (("acople_flujo.html", flujo_animado), ("acople_caminos.html", caminos_animado)):
        with open(os.path.join(AQUI, nombre), "w", encoding="utf-8") as fh:
            fh.write(f())
        print("escrito", nombre)

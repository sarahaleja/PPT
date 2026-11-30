"""Genera la animación de la descarga (Paso 2): fragmento HTML interactivo y SVG fijo para GitHub.

Circuito RLC de la Tabla 2.1 de Wu et al. (2025). La corriente va y vuelve, el condensador cambia de carga,
el arco brilla según |V_C·I| y dos contadores acumulan la energía que llega a la superficie con las dos
lecturas de la fórmula de Wu: 0.05·|V_C·I| y 0.05·I²·R_eq.
"""
import math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
C, V0, R, L = 12e-6, 1500.0, 25.28e-3, 51.33e-9
A_G, F = 45e-3 * 15e-3, 0.05
W, H = 780, 450
YT, YB = 50, 330                  # cable superior e inferior
XC = 80                           # condensador
XF = 540                          # cara del PTFE
YE1, YE2 = 120, 272               # placas de los electrodos (borde superior)


def estado(t):
    w0 = 1 / math.sqrt(L * C); a = R / (2 * L); wd = math.sqrt(w0**2 - a**2)
    I = V0 / (L * wd) * math.exp(-a * t) * math.sin(wd * t)
    Vc = V0 * math.exp(-a * t) * (math.cos(wd * t) + a / wd * math.sin(wd * t))
    return I, Vc


def energias(t, n=4000):
    e_abs = e_r = 0.0
    dt = t / n
    for k in range(n):
        I, Vc = estado((k + .5) * dt)
        e_abs += F * abs(Vc * I) * dt
        e_r += F * I * I * R * dt
    return e_abs, e_r


def chevron(x, y, ident, sentido=1):
    return f'<path id="{ident}" class="c2-chev" d="M{x - 6 * sentido},{y - 7} L{x + 6 * sentido},{y} L{x - 6 * sentido},{y + 7}" />'


def svg(estatico, t=0.61e-6):
    I, Vc = estado(t)
    e_abs, e_r = energias(t)
    E0 = .5 * C * V0**2
    clase = "" if estatico else ' class="c2-svg"'
    p = [f'<svg viewBox="0 0 {W} {H}"{clase} role="img" xmlns="http://www.w3.org/2000/svg" '
         'aria-label="Circuito RLC de la descarga: el condensador se descarga a través de la resistencia y la inductancia hacia los electrodos; '
         'la corriente oscila, el arco calienta la cara del PTFE y la energía que llega a la superficie depende de cómo se lea la fórmula de Wu.">']
    p.append('<defs><marker id="c2-punta" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="16" markerHeight="16" markerUnits="userSpaceOnUse" orient="auto">'
             '<path d="M0,0 L10,5 L0,10 z" class="c2-relleno-calor"/></marker>'
             '<radialGradient id="c2-arco" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#cfe3ff" stop-opacity=".95"/>'
             '<stop offset="60%" stop-color="#7fb0f0" stop-opacity=".45"/><stop offset="100%" stop-color="#7fb0f0" stop-opacity="0"/></radialGradient>'
             '<radialGradient id="c2-arco-vuelve" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ffe2b8" stop-opacity=".95"/>'
             '<stop offset="60%" stop-color="#f2a65a" stop-opacity=".45"/><stop offset="100%" stop-color="#f2a65a" stop-opacity="0"/></radialGradient></defs>')
    if estatico:
        p.append('<rect width="100%" height="100%" fill="#ffffff"/>')
    # cables
    p.append(f'<polyline class="c2-cable" points="{XC},{YT + 120} {XC},{YT} 200,{YT}"/>')
    p.append(f'<polyline class="c2-cable" points="270,{YT} 330,{YT}"/>')
    p.append(f'<polyline class="c2-cable" points="426,{YT} 700,{YT} 700,{YE1}"/>')
    p.append(f'<polyline class="c2-cable" points="{XC},{YT + 140} {XC},{YB} 700,{YB} 700,{YE2 + 14}"/>')
    # condensador
    p.append(f'<line class="c2-placa" x1="{XC - 26}" y1="{YT + 120}" x2="{XC + 26}" y2="{YT + 120}"/>')
    p.append(f'<line class="c2-placa" x1="{XC - 26}" y1="{YT + 140}" x2="{XC + 26}" y2="{YT + 140}"/>')
    sup, inf = ("+", "−") if Vc >= 0 else ("−", "+")
    p.append(f'<text id="c2-q1" x="{XC + 34}" y="{YT + 118}" class="c2-txt c2-grande">{sup}</text>')
    p.append(f'<text id="c2-q2" x="{XC + 34}" y="{YT + 156}" class="c2-txt c2-grande">{inf}</text>')
    p.append(f'<text x="{XC - 34}" y="{YT + 134}" class="c2-txt c2-negrita" text-anchor="end">C</text>')
    p.append(f'<text id="c2-vc" x="{XC - 34}" y="{YT + 152}" class="c2-txt c2-chico" text-anchor="end">{Vc:.0f} V</text>')
    # resistencia
    zz = " ".join(f"{200 + 7 * k},{YT + (0 if k in (0, 10) else (-8 if k % 2 else 8))}" for k in range(11))
    p.append(f'<polyline class="c2-cable" points="{zz}"/>')
    p.append(f'<text x="235" y="{YT - 16}" class="c2-txt c2-negrita" text-anchor="middle">R<tspan baseline-shift="sub" font-size="9">eq</tspan></text>')
    # inductancia
    bob = " ".join(f"a 12 12 0 0 1 24 0" for _ in range(4))
    p.append(f'<path class="c2-cable" d="M330,{YT} {bob}" fill="none"/>')
    p.append(f'<text x="378" y="{YT - 18}" class="c2-txt c2-negrita" text-anchor="middle">L<tspan baseline-shift="sub" font-size="9">eq</tspan></text>')
    # electrodos, barra y arco
    p.append(f'<rect x="{XF - 20}" y="{YE1}" width="200" height="14" rx="2" class="c2-electrodo"/>')
    p.append(f'<rect x="{XF - 20}" y="{YE2}" width="200" height="14" rx="2" class="c2-electrodo"/>')
    p.append(f'<text x="{XF + 186}" y="{YE1 + 11}" class="c2-txt c2-chico">cátodo</text>')
    p.append(f'<text x="{XF + 186}" y="{YE2 + 11}" class="c2-txt c2-chico">ánodo</text>')
    brillo = min(1.0, abs(Vc * I) / 1.54e7)
    grad = "c2-arco" if Vc * I >= 0 else "c2-arco-vuelve"
    p.append(f'<ellipse id="c2-plasma" cx="{XF + 72}" cy="{(YE1 + YE2 + 14) / 2}" rx="74" ry="62" fill="url(#{grad})" opacity="{brillo:.2f}"/>')
    p.append(f'<rect x="380" y="160" width="{XF - 380}" height="100" class="c2-barra"/>')
    p.append(f'<text x="392" y="182" class="c2-txt c2-oscuro">PTFE</text>')
    ancho = 1 + 9 * min(1.0, F * abs(Vc * I) / A_G / 1.14e9)
    p.append(f'<line id="c2-flujo" x1="{XF + 50}" y1="210" x2="{XF + 8}" y2="210" class="c2-flujo" stroke-width="{ancho:.1f}" marker-end="url(#c2-punta)"/>')
    p.append(f'<text x="{XF + 30}" y="194" class="c2-txt c2-chico" text-anchor="middle">I<tspan baseline-shift="sub" font-size="8">0</tspan></text>')
    # flechas de corriente
    for k, x in enumerate([140, 300, 470, 620]):
        p.append(chevron(x, YT, f"c2-ch-s{k}"))
    for k, x in enumerate([620, 400, 200]):
        p.append(chevron(x, YB, f"c2-ch-i{k}", -1))
    p.append(f'<text id="c2-i" x="560" y="{YT - 14}" class="c2-txt c2-chico">I = {I / 1e3:.1f} kA</text>')
    # panel inferior
    VC = 'V<tspan baseline-shift="sub" font-size="9">C</tspan>'
    REQ = 'R<tspan baseline-shift="sub" font-size="9">eq</tspan>'
    pos, neg = ("visible", "hidden") if Vc * I >= 0 else ("hidden", "visible")
    p.append(f'<line x1="30" y1="{YB + 26}" x2="{W - 30}" y2="{YB + 26}" class="c2-sep"/>')
    p.append(f'<text id="c2-t" x="30" y="{YB + 50}" class="c2-txt c2-negrita">t = {t * 1e6:.2f} µs</text>')
    p.append(f'<text id="c2-fase-pos" x="30" y="{YB + 72}" class="c2-txt" visibility="{pos}">{VC}·I &gt; 0: el condensador entrega energía</text>')
    p.append(f'<text id="c2-fase-neg" x="30" y="{YB + 72}" class="c2-txt" visibility="{neg}">{VC}·I &lt; 0: la energía vuelve al condensador</text>')
    p.append(f'<text x="30" y="{YB + 94}" class="c2-txt c2-chico c2-tenue">El brillo del arco sigue |{VC}·I|; en ámbar cuando {VC}·I &lt; 0.</text>')
    p.append(f'<text x="470" y="{YB + 50}" class="c2-txt c2-negrita">Energía que llega a la superficie</text>')
    p.append(f'<text x="470" y="{YB + 72}" class="c2-txt">con 0.05·|{VC}·I|: <tspan id="c2-eabs">{e_abs:.3f} J ({100 * e_abs / E0:.1f} % de E₀)</tspan></text>')
    p.append(f'<text x="470" y="{YB + 94}" class="c2-txt">con 0.05·I²{REQ}: <tspan id="c2-er">{e_r:.3f} J ({100 * e_r / E0:.1f} % de E₀)</tspan></text>')
    p.append('</svg>')
    return "".join(p), I, Vc


CSS = '''<style>
.c2 { display: flex; flex-direction: column; gap: 8px; margin: 4px 0; }
.c2-svg { width: 100%; height: auto; background: var(--hoja, #fff); border: 1px solid var(--linea, #dde2ea); border-radius: 6px; }
.c2 figcaption { font-size: .85rem; color: var(--tenue, #5b6575); }
.c2-txt { font: 13px sans-serif; fill: var(--tinta, #1b2330); }
.c2-chico { font-size: 11.5px; }
.c2-grande { font-size: 18px; font-weight: bold; }
.c2-negrita { font-weight: bold; }
.c2-tenue { fill: var(--tenue, #5b6575); }
.c2-oscuro { fill: #1b2330; }
.c2-cable { stroke: var(--tinta, #1b2330); stroke-width: 2; fill: none; }
.c2-placa { stroke: var(--tinta, #1b2330); stroke-width: 4; }
.c2-electrodo { fill: var(--tenue, #5b6575); opacity: .55; }
.c2-barra { fill: #e8ecf2; stroke: var(--tinta, #1b2330); stroke-width: 1.5; }
.c2-flujo { stroke: #c8442a; }
.c2-relleno-calor { fill: #c8442a; }
.c2-chev { stroke: var(--acento, #1f4f9a); stroke-width: 3; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.c2-sep { stroke: var(--linea, #dde2ea); }
.c2-ctrl { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; font-size: .85rem; color: var(--tenue, #5b6575); }
.c2-ctrl button { font: inherit; color: var(--acento, #1f4f9a); background: var(--hoja, #fff); border: 1px solid var(--acento, #1f4f9a); border-radius: 4px; padding: 4px 12px; cursor: pointer; }
.c2-ctrl button:hover, .c2-ctrl button:focus-visible { background: var(--acento-suave, #e8eef8); outline: none; }
.c2-ctrl input[type=range] { flex: 1; min-width: 160px; accent-color: var(--acento, #1f4f9a); }
</style>'''

JS = r'''<script>
(function () {
  const C = %(C)r, V0 = %(V0)r, R = %(R)r, L = %(L)r, AG = %(AG)r, F = %(F)r, TMAX = 15e-6, DUR = 15000;
  const w0 = 1 / Math.sqrt(L * C), a = R / (2 * L), wd = Math.sqrt(w0 * w0 - a * a), E0 = .5 * C * V0 * V0;
  const est = t => { const e = Math.exp(-a * t);
    return [V0 / (L * wd) * e * Math.sin(wd * t), V0 * e * (Math.cos(wd * t) + a / wd * Math.sin(wd * t))]; };
  // energías acumuladas precalculadas
  const N = 3000, eAbs = new Float64Array(N + 1), eR = new Float64Array(N + 1), dt = TMAX / N;
  for (let k = 0; k < N; k++) { const [I, V] = est((k + .5) * dt); eAbs[k + 1] = eAbs[k] + F * Math.abs(V * I) * dt; eR[k + 1] = eR[k] + F * I * I * R * dt; }
  const $ = id => document.getElementById(id);
  const plasma = $("c2-plasma"), flujo = $("c2-flujo"), slider = $("c2-slider"), boton = $("c2-play");
  const chevS = [0, 1, 2, 3].map(k => $("c2-ch-s" + k)), chevI = [0, 1, 2].map(k => $("c2-ch-i" + k));
  const centros = el => { const b = el.getBBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
  const cS = chevS.map(centros), cI = chevI.map(centros);
  let frac = 0, corriendo = !window.matchMedia("(prefers-reduced-motion: reduce)").matches, previo = null;
  function dibujar() {
    const t = frac * TMAX, [I, V] = est(t), P = V * I, k = Math.min(N, Math.round(frac * N));
    const dir = I >= 0 ? 1 : -1, op = Math.min(1, .15 + Math.abs(I) / 17.5e3);
    chevS.forEach((el, i) => { el.setAttribute("transform", `translate(${cS[i][0]},${cS[i][1]}) scale(${dir},1) translate(${-cS[i][0]},${-cS[i][1]})`); el.style.opacity = op; });
    chevI.forEach((el, i) => { el.setAttribute("transform", `translate(${cI[i][0]},${cI[i][1]}) scale(${dir},1) translate(${-cI[i][0]},${-cI[i][1]})`); el.style.opacity = op; });
    plasma.setAttribute("opacity", Math.min(1, Math.abs(P) / 1.54e7).toFixed(2));
    plasma.setAttribute("fill", P >= 0 ? "url(#c2-arco)" : "url(#c2-arco-vuelve)");
    flujo.setAttribute("stroke-width", (1 + 9 * Math.min(1, F * Math.abs(P) / AG / 1.14e9)).toFixed(1));
    $("c2-q1").textContent = V >= 0 ? "+" : "−"; $("c2-q2").textContent = V >= 0 ? "−" : "+";
    $("c2-vc").textContent = V.toFixed(0) + " V"; $("c2-i").textContent = "I = " + (I / 1e3).toFixed(1) + " kA";
    $("c2-t").textContent = "t = " + (t * 1e6).toFixed(2) + " µs";
    $("c2-fase-pos").setAttribute("visibility", P >= 0 ? "visible" : "hidden"); $("c2-fase-neg").setAttribute("visibility", P >= 0 ? "hidden" : "visible");
    $("c2-eabs").textContent = `${eAbs[k].toFixed(3)} J (${(100 * eAbs[k] / E0).toFixed(1)} % de E₀)`;
    $("c2-er").textContent = `${eR[k].toFixed(3)} J (${(100 * eR[k] / E0).toFixed(1)} % de E₀)`;
    slider.value = Math.round(frac * 1000);
  }
  function paso(ts) {
    if (previo !== null && corriendo) { frac += (ts - previo) / DUR; if (frac > 1) { frac = 1; corriendo = false; boton.textContent = "Reproducir"; } dibujar(); }
    previo = ts; requestAnimationFrame(paso);
  }
  boton.addEventListener("click", () => { if (frac >= 1) frac = 0; corriendo = !corriendo; boton.textContent = corriendo ? "Pausar" : "Reproducir"; });
  $("c2-reset").addEventListener("click", () => { frac = 0; dibujar(); });
  slider.addEventListener("input", () => { frac = slider.value / 1000; corriendo = false; boton.textContent = "Reproducir"; dibujar(); });
  boton.textContent = corriendo ? "Pausar" : "Reproducir";
  if (!corriendo) frac = .61 / 15;
  dibujar(); requestAnimationFrame(paso);
})();
</script>'''

PIE = ('<figcaption>La descarga del circuito de la Tabla 2.1, 15 µs en 15 s. La corriente cambia de sentido varias veces. '
       'Cuando V<sub>C</sub>·I es negativo la energía vuelve al condensador, pero la lectura 0.05·|V<sub>C</sub>·I| la cuenta igual como calor: '
       'al final de la descarga entrega el 9.1 % de la energía almacenada, frente al 5 % de 0.05·I²R<sub>eq</sub>.</figcaption>')

cuerpo, _, _ = svg(False)
frag = (CSS + '<figure class="c2">' + cuerpo +
        '<div class="c2-ctrl"><button id="c2-play" type="button">Pausar</button><button id="c2-reset" type="button">Reiniciar</button>'
        '<input id="c2-slider" type="range" min="0" max="1000" value="0" aria-label="Tiempo de la descarga"></div>' + PIE + '</figure>' +
        JS.replace('%(C)r', repr(C)).replace('%(V0)r', repr(V0)).replace('%(R)r', repr(R)).replace('%(L)r', repr(L)).replace('%(AG)r', repr(A_G)).replace('%(F)r', repr(F)))
open(os.path.join(AQUI, "paso2_circuito.html"), "w", encoding="utf-8").write(frag)

estilo_fijo = ('<style>.c2-txt{font:13px sans-serif;fill:#1b2330}.c2-chico{font-size:11.5px}.c2-grande{font-size:18px;font-weight:bold}'
               '.c2-negrita{font-weight:bold}.c2-tenue{fill:#5b6575}.c2-oscuro{fill:#1b2330}.c2-cable{stroke:#1b2330;stroke-width:2;fill:none}'
               '.c2-placa{stroke:#1b2330;stroke-width:4}.c2-electrodo{fill:#5b6575;opacity:.55}.c2-barra{fill:#e8ecf2;stroke:#1b2330;stroke-width:1.5}'
               '.c2-flujo{stroke:#c8442a}.c2-relleno-calor{fill:#c8442a}.c2-chev{stroke:#1f4f9a;stroke-width:3;fill:none;stroke-linecap:round;stroke-linejoin:round}'
               '.c2-sep{stroke:#dde2ea}</style>')
fijo, _, _ = svg(True)
fijo = fijo.replace("</defs>", "</defs>" + estilo_fijo, 1)
open(os.path.join(AQUI, "paso2_circuito.svg"), "w", encoding="utf-8").write(fijo)
e_abs, e_r = energias(15e-6)
print("ok", round(e_abs, 3), round(e_r, 3))

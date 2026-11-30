"""Genera la animación del dominio 1D (Paso 0): fragmento HTML interactivo y SVG fijo para GitHub."""
import math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 680, 330
X0, X1 = 70, 470          # cola (x = 0) y cara inicial (x = s0) en píxeles
Y0, Y1 = 70, 190          # borde superior e inferior de la barra
NTIRAS = 80               # franjas verticales: la temperatura solo depende de x

def color(f):
    """Rampa de temperatura: f = 0 (frío) a 1 (superficie)."""
    stops = [(0.0, (232, 236, 242)), (0.35, (240, 196, 120)), (0.7, (222, 120, 60)), (1.0, (179, 38, 30))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if f <= b:
            u = (f - a) / (b - a)
            return "rgb(%d,%d,%d)" % tuple(round(ca[i] + u * (cb[i] - ca[i])) for i in range(3))
    return "rgb(179,38,30)"

def perfil(t):
    """Estado conceptual a la fracción de tiempo t (0..1): devuelve (cara, interfaz, delta)."""
    delta = 150 * math.sqrt(max(t, 1e-4))        # penetración térmica ~ sqrt(t)
    rec = 18 * max(0.0, t - 0.25) / 0.75          # recesión exagerada
    cara = X1 - rec
    fm = 0.45                                     # fracción de temperatura que marca la fusión
    interfaz = cara - delta * 0.55 if t > 0.12 else cara
    return cara, interfaz, delta

def svg_estatico(t=0.7):
    cara, interfaz, delta = perfil(t)
    tiras = []
    ancho = (cara - X0) / NTIRAS
    for i in range(NTIRAS):
        x = X0 + i * ancho
        f = math.exp(-max(cara - (x + ancho / 2), 0) / (delta * 0.6))
        tiras.append(f'<rect x="{x:.2f}" y="{Y0}" width="{ancho + 0.6:.2f}" height="{Y1 - Y0}" fill="{color(f)}"/>')
    return dibujo("".join(tiras), cara, interfaz, estatico=True)

def dibujo(tiras, cara, interfaz, estatico=False):
    flechas = "".join(
        f'<line x1="{cara + 62}" y1="{y}" x2="{cara + 12}" y2="{y}" class="d1-flecha" marker-end="url(#d1-punta)"/>'
        for y in range(Y0 + 12, Y1 - 4, 24))
    return f'''<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="d1-tit d1-desc" class="d1-svg" xmlns="http://www.w3.org/2000/svg">
<title id="d1-tit">Dominio unidimensional del modelo de Wu</title>
<desc id="d1-desc">Barra de PTFE entre x = 0 y x = s. El arco entrega el mismo flujo de calor en toda la cara, así que la temperatura solo cambia a lo largo de x.</desc>
<defs><marker id="d1-punta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="d1-punta"/></marker>
<linearGradient id="d1-rampa"><stop offset="0" stop-color="rgb(232,236,242)"/><stop offset=".35" stop-color="rgb(240,196,120)"/><stop offset=".7" stop-color="rgb(222,120,60)"/><stop offset="1" stop-color="rgb(179,38,30)"/></linearGradient>
<radialGradient id="d1-arco" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#cfe3ff" stop-opacity=".95"/><stop offset="60%" stop-color="#7fb0f0" stop-opacity=".45"/><stop offset="100%" stop-color="#7fb0f0" stop-opacity="0"/></radialGradient></defs>
<rect x="{X1 - 10}" y="{Y0 - 34}" width="190" height="16" rx="2" class="d1-electrodo"/><text x="{X1 + 85}" y="{Y0 - 40}" class="d1-et" text-anchor="middle">cátodo</text>
<rect x="{X1 - 10}" y="{Y1 + 18}" width="190" height="16" rx="2" class="d1-electrodo"/><text x="{X1 + 85}" y="{Y1 + 50}" class="d1-et" text-anchor="middle">ánodo</text>
<ellipse id="d1-plasma" cx="{cara + 70}" cy="{(Y0 + Y1) / 2}" rx="78" ry="{(Y1 - Y0) / 2 + 16}" fill="url(#d1-arco)"/>
<text x="{X1 + 150}" y="{(Y0 + Y1) / 2 + 4}" class="d1-et" text-anchor="middle">arco</text>
<g id="d1-tiras">{tiras}</g>
<rect id="d1-borde" x="{X0}" y="{Y0}" width="{cara - X0:.2f}" height="{Y1 - Y0}" class="d1-barra"/>
<line id="d1-sm" x1="{interfaz:.2f}" y1="{Y0}" x2="{interfaz:.2f}" y2="{Y1}" class="d1-interfaz"/>
<g id="d1-flechas">{flechas}</g>
<text id="d1-fund" x="{(interfaz + cara) / 2:.2f}" y="{Y0 - 8}" class="d1-et" text-anchor="middle">fundido</text>
<rect x="{W - 170}" y="{H - 44}" width="120" height="10" fill="url(#d1-rampa)" stroke="#9aa5b6" stroke-width=".5"/>
<text x="{W - 176}" y="{H - 35}" class="d1-et d1-tenue" text-anchor="end">T baja</text>
<text x="{W - 44}" y="{H - 35}" class="d1-et d1-tenue">T alta</text>
<text x="{X0 + 10}" y="{Y0 + 22}" class="d1-et d1-claro">PTFE sólido</text>
<line x1="{X0}" y1="{Y1 + 70}" x2="{X1 + 20}" y2="{Y1 + 70}" class="d1-eje" marker-end="url(#d1-punta)"/>
<text x="{X1 + 28}" y="{Y1 + 74}" class="d1-et">x</text>
<line x1="{X0}" y1="{Y1 + 64}" x2="{X0}" y2="{Y1 + 76}" class="d1-eje"/><text x="{X0}" y="{Y1 + 92}" class="d1-et" text-anchor="middle">0 (cola)</text>
<g id="d1-marca-sm"><line x1="{interfaz:.2f}" y1="{Y1 + 64}" x2="{interfaz:.2f}" y2="{Y1 + 76}" class="d1-eje"/><text x="{interfaz:.2f}" y="{Y1 + 92}" class="d1-et" text-anchor="end">s<tspan baseline-shift="sub" font-size="10">m</tspan>(t)</text></g>
<g id="d1-marca-s"><line x1="{cara:.2f}" y1="{Y1 + 64}" x2="{cara:.2f}" y2="{Y1 + 76}" class="d1-eje"/><text x="{cara + 4:.2f}" y="{Y1 + 92}" class="d1-et">s(t)</text></g>
<line id="d1-sonda" x1="0" y1="{Y0 - 6}" x2="0" y2="{Y1 + 6}" class="d1-sonda" visibility="hidden"/>
<text id="d1-sonda-t" x="0" y="{Y0 - 10}" class="d1-et" text-anchor="middle" visibility="hidden"></text>
<text x="{X0}" y="{H - 12}" class="d1-et d1-tenue">{"Escala exagerada: en un pulso real la capa calentada mide del orden de 1 µm." if estatico else "Escala exagerada: en un pulso real la capa calentada mide del orden de 1 µm. Pasa el cursor sobre la barra."}</text>
</svg>'''

CSS = '''<style>
.d1 { display: flex; flex-direction: column; gap: 8px; margin: 4px 0; }
.d1-svg { width: 100%; height: auto; background: var(--hoja, #fff); border: 1px solid var(--linea, #dde2ea); border-radius: 6px; }
.d1-barra { fill: none; stroke: var(--tinta, #1b2330); stroke-width: 1.5; }
.d1-interfaz { stroke: var(--tinta, #1b2330); stroke-width: 1.5; stroke-dasharray: 5 4; }
.d1-electrodo { fill: var(--tenue, #5b6575); opacity: .55; }
.d1-flecha { stroke: var(--acento, #1f4f9a); stroke-width: 2; }
.d1-punta { fill: var(--acento, #1f4f9a); }
.d1-eje { stroke: var(--tinta, #1b2330); stroke-width: 1.2; fill: none; }
.d1-sonda { stroke: var(--tinta, #1b2330); stroke-width: 1; stroke-dasharray: 2 3; }
.d1-et { font: 13px sans-serif; fill: var(--tinta, #1b2330); }
.d1-claro { fill: #1b2330; }
.d1-tenue { fill: var(--tenue, #5b6575); font-size: 12px; }
.d1-ctrl { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; font-size: .85rem; color: var(--tenue, #5b6575); }
.d1-ctrl button { font: inherit; color: var(--acento, #1f4f9a); background: var(--hoja, #fff); border: 1px solid var(--acento, #1f4f9a); border-radius: 4px; padding: 4px 12px; cursor: pointer; }
.d1-ctrl button:hover, .d1-ctrl button:focus-visible { background: var(--acento-suave, #e8eef8); outline: none; }
</style>'''

JS = r'''<script>
(function () {
  const X0 = %(X0)d, X1 = %(X1)d, Y0 = %(Y0)d, Y1 = %(Y1)d, N = %(N)d, DUR = 9000;
  const stops = [[0,[232,236,242]],[.35,[240,196,120]],[.7,[222,120,60]],[1,[179,38,30]]];
  function color(f) {
    for (let k = 0; k < stops.length - 1; k++) {
      const [a, ca] = stops[k], [b, cb] = stops[k + 1];
      if (f <= b) { const u = (f - a) / (b - a); return `rgb(${ca.map((c, i) => Math.round(c + u * (cb[i] - c))).join(",")})`; }
    }
    return "rgb(179,38,30)";
  }
  const svgNS = "http://www.w3.org/2000/svg";
  const g = document.getElementById("d1-tiras"); g.innerHTML = "";
  const tiras = [];
  for (let i = 0; i < N; i++) { const r = document.createElementNS(svgNS, "rect"); r.setAttribute("y", Y0); r.setAttribute("height", Y1 - Y0); g.appendChild(r); tiras.push(r); }
  const borde = document.getElementById("d1-borde"), sm = document.getElementById("d1-sm"),
        msm = document.getElementById("d1-marca-sm"), ms = document.getElementById("d1-marca-s"),
        flechas = document.getElementById("d1-flechas"), plasma = document.getElementById("d1-plasma"),
        sonda = document.getElementById("d1-sonda"), fund = document.getElementById("d1-fund"), sondaT = document.getElementById("d1-sonda-t"),
        boton = document.getElementById("d1-play"), tiempo = document.getElementById("d1-t");
  let t = 0, corriendo = !window.matchMedia("(prefers-reduced-motion: reduce)").matches, previo = null, estado = null;
  function perfil(t) {
    const delta = 150 * Math.sqrt(Math.max(t, 1e-4)), rec = 18 * Math.max(0, t - .25) / .75, cara = X1 - rec;
    const interfaz = t > .12 ? cara - delta * .55 : cara;
    return { cara, interfaz, delta };
  }
  function temp(x, e) { return Math.exp(-Math.max(e.cara - x, 0) / (e.delta * .6)); }
  function dibujar() {
    const e = perfil(t); estado = e;
    const ancho = (e.cara - X0) / N;
    tiras.forEach((r, i) => { const x = X0 + i * ancho; r.setAttribute("x", x); r.setAttribute("width", ancho + .6); r.setAttribute("fill", color(temp(x + ancho / 2, e))); });
    borde.setAttribute("width", e.cara - X0);
    [sm].forEach(l => { l.setAttribute("x1", e.interfaz); l.setAttribute("x2", e.interfaz); l.style.opacity = t > .12 ? 1 : 0; });
    msm.setAttribute("transform", `translate(${e.interfaz - %(I0)f},0)`); msm.style.opacity = t > .12 ? 1 : 0;
    ms.setAttribute("transform", `translate(${e.cara - %(C0)f},0)`);
    flechas.setAttribute("transform", `translate(${e.cara - %(C0)f},0)`);
    plasma.setAttribute("cx", e.cara + 70);
    fund.setAttribute("x", (e.interfaz + e.cara) / 2); fund.style.opacity = t > .2 ? 1 : 0;
    tiempo.textContent = t < .12 ? "Etapa 1: calentamiento del sólido" : "Etapa 2: aparece el fundido entre la interfaz y la superficie";
  }
  function paso(ts) {
    if (previo !== null && corriendo) { t += (ts - previo) / DUR; if (t > 1) t = 0; dibujar(); }
    previo = ts; requestAnimationFrame(paso);
  }
  boton.addEventListener("click", () => { corriendo = !corriendo; boton.textContent = corriendo ? "Pausar" : "Reproducir"; });
  document.getElementById("d1-reset").addEventListener("click", () => { t = 0; dibujar(); });
  boton.textContent = corriendo ? "Pausar" : "Reproducir";
  const svg = document.querySelector(".d1-svg");
  svg.addEventListener("pointermove", ev => {
    const p = svg.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY;
    const q = p.matrixTransform(svg.getScreenCTM().inverse());
    if (!estado || q.x < X0 || q.x > estado.cara || q.y < Y0 - 20 || q.y > Y1 + 20) { sonda.setAttribute("visibility", "hidden"); sondaT.setAttribute("visibility", "hidden"); return; }
    sonda.setAttribute("x1", q.x); sonda.setAttribute("x2", q.x); sonda.setAttribute("visibility", "visible");
    sondaT.setAttribute("x", q.x); sondaT.textContent = "misma T en toda la altura";
    sondaT.setAttribute("visibility", "visible");
  });
  svg.addEventListener("pointerleave", () => { sonda.setAttribute("visibility", "hidden"); sondaT.setAttribute("visibility", "hidden"); });
  t = corriendo ? 0 : .7; dibujar(); requestAnimationFrame(paso);
})();
</script>'''

cara0, int0, d0 = perfil(0.7)
frag = (CSS + '<figure class="d1">' + svg_estatico(0.7) +
        '<div class="d1-ctrl"><button id="d1-play" type="button">Pausar</button>'
        '<button id="d1-reset" type="button">Reiniciar</button><span id="d1-t" aria-live="polite"></span></div></figure>' +
        JS % dict(X0=X0, X1=X1, Y0=Y0, Y1=Y1, N=NTIRAS, I0=int0, C0=cara0))
open(os.path.join(AQUI, "paso0_dominio.html"), "w", encoding="utf-8").write(frag)

# SVG fijo para la vista de GitHub (sin variables CSS: colores explícitos)
fijo = svg_estatico(0.7).replace('class="d1-svg" ', '')
estilo_fijo = ('<style>.d1-barra{fill:none;stroke:#1b2330;stroke-width:1.5}.d1-interfaz{stroke:#1b2330;stroke-width:1.5;stroke-dasharray:5 4}'
               '.d1-electrodo{fill:#5b6575;opacity:.55}.d1-flecha{stroke:#1f4f9a;stroke-width:2}.d1-punta{fill:#1f4f9a}'
               '.d1-eje{stroke:#1b2330;stroke-width:1.2;fill:none}.d1-sonda{display:none}.d1-et{font:13px sans-serif;fill:#1b2330}'
               '.d1-tenue{fill:#5b6575;font-size:12px}</style><rect width="100%" height="100%" fill="#ffffff"/>')
fijo = fijo.replace('</defs>', '</defs>' + estilo_fijo, 1)
open(os.path.join(AQUI, "paso0_dominio.svg"), "w", encoding="utf-8").write(fijo)
print("ok")

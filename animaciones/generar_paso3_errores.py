"""Genera los diagramas de error del Paso 3 (SVG fijos, dibujados para el ancho de una columna).

paso3_error_absorcion.svg: la Ec. 2.2 (correcta) frente a la Ec. 2.1 resuelta tal como está escrita.
paso3_error_signo.svg: los dos lados de la Ec. 2.4 con los números del instante en que la superficie llega a 600 K.
paso3_error_energia.svg: balance de energía de la barra con la fuente en volumen de la Ec. 2.3.
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
TINTA, TENUE, ACENTO, CALOR, ROJO, VERDE = "#1b2330", "#5b6575", "#1f4f9a", "#c8442a", "#b3261e", "#2c7a4b"
W = 520

ESTILO = (f'<style>.t{{font:13px sans-serif;fill:{TINTA}}}.c{{font-size:12px}}.n{{font-weight:bold}}.g{{fill:{TENUE}}}'
          f'.r{{fill:{ROJO}}}.v{{fill:{VERDE}}}.borde{{fill:none;stroke:{TINTA};stroke-width:1.5}}'
          f'.eje{{stroke:{TINTA};stroke-width:1.3;fill:none}}.sep{{stroke:#dde2ea}}</style>')


def esc(s):
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', s)
    return re.sub(r"\^\{([^}]+)\}", r'<tspan baseline-shift="super" font-size="9">\1</tspan>', s)


def T(x, y, s, clase="t", anc="start"):
    return f'<text x="{x}" y="{y}" class="{clase}" text-anchor="{anc}">{esc(s)}</text>'


def inicio(H, etiqueta):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" aria-label="{etiqueta}"><defs>'
            f'<marker id="m-c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{CALOR}"/></marker>'
            f'<marker id="m-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ROJO}"/></marker>'
            f'<marker id="m-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{TINTA}"/></marker>'
            '<linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#e8ecf2"/><stop offset=".7" stop-color="#f0c478"/><stop offset="1" stop-color="#c8442a"/></linearGradient>'
            '</defs>' + ESTILO + '<rect width="100%" height="100%" fill="#ffffff"/>')


def barra(p, y, h=56, x0=20, x1=380, relleno="#e8ecf2"):
    p.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{relleno}"/>')
    p.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" class="borde"/>')
    p.append(T(x0 + 6, y + h + 16, "cola, x = 0", "t c g"))
    p.append(T(x1, y + h + 16, "superficie, x = s", "t c g", "end"))


def absorcion():
    H = 360
    p = [inicio(H, "La Ec. 2.2 da un flujo que se debilita al entrar en la barra; la Ec. 2.1 resuelta tal como está escrita da un flujo que crece hacia la cola, lo que es imposible.")]
    x0, x1, alto = 24, 380, 74
    casos = [(14, "Ec. 2.2: el flujo se debilita al entrar", "Correcto", "v", 0.45, CALOR, "I(0) < I(s)"),
             (186, "Ec. 2.1 resuelta tal como está escrita", "Imposible", "r", 1.0, ROJO, "I(0) > I(s)")]
    for y, titulo, veredicto, clase, factor, color, rel in casos:
        p.append(f'<text x="{x0}" y="{y + 16}" class="t n" style="font-size:15px">{esc(titulo)}</text>')
        p.append(f'<text x="{W - 12}" y="{y + 16}" class="t n {clase}" text-anchor="end" style="font-size:15px">{veredicto}</text>')
        yb = y + 30; ym = yb + alto / 2
        p.append(f'<rect x="{x0}" y="{yb}" width="{x1 - x0}" height="{alto}" fill="#e8ecf2"/>')
        hs = 34                                   # ancho de la banda en la superficie
        ht = hs * (0.35 if factor < 1 else 1.95)  # ancho en la cola (exagerado)
        p.append(f'<polygon points="{x1},{ym - hs / 2} {x0},{ym - ht / 2} {x0},{ym + ht / 2} {x1},{ym + hs / 2}" fill="{color}" opacity=".75"/>')
        p.append(f'<rect x="{x0}" y="{yb}" width="{x1 - x0}" height="{alto}" class="borde"/>')
        p.append(f'<line x1="{x1 + 58}" y1="{ym}" x2="{x1 + 6}" y2="{ym}" stroke="{CALOR}" stroke-width="5" marker-end="url(#m-c)"/>')
        p.append(f'<text x="{x1 + 30}" y="{ym - 12}" class="t" text-anchor="middle" style="font-size:14px">I(s)</text>')
        p.append(f'<text x="{x0}" y="{yb + alto + 20}" class="t c g" style="font-size:13px">cola</text>')
        p.append(f'<text x="{x1}" y="{yb + alto + 20}" class="t c g" text-anchor="end" style="font-size:13px">superficie</text>')
        p.append(f'<text x="{(x0 + x1) / 2}" y="{yb + alto + 40}" class="t n {clase}" text-anchor="middle" style="font-size:15px">{esc(rel)}</text>')
    p.append(f'<text x="{W / 2}" y="{H - 8}" class="t c g" text-anchor="middle" style="font-size:13px">ancho de la banda = intensidad del flujo (escala exagerada)</text>')
    p.append('</svg>')
    return "".join(p)


def signo():
    H = 330
    p = [inicio(H, "Con x desde la cola la temperatura sube hacia la superficie, el gradiente es positivo y el lado izquierdo de la Ec. 2.4 sale negativo mientras el derecho es positivo.")]
    p.append(T(20, 20, "Instante en que la superficie llega a 600 K (t = 0.25 µs)", "t n"))
    barra(p, 34, relleno="url(#gr)")
    p.append(T(26, 54, "300 K", "t c"))
    p.append(T(374, 54, "600 K", "t c", "end"))
    p.append(f'<line x1="440" y1="62" x2="388" y2="62" stroke="{CALOR}" stroke-width="2.6" marker-end="url(#m-c)"/>')
    p.append(T(446, 66, "arco", "t c"))
    p.append(f'<line x1="200" y1="128" x2="372" y2="128" class="eje" marker-end="url(#m-t)"/>')
    p.append(T(200, 146, "T sube hacia la superficie  ⇒  ∂T/∂x > 0", "t c"))
    filas = [(178, "lado izquierdo:", "−k ∂T/∂x = −(0.42)(+1.7×10^{9})", "= −7.1×10^{8} W/m²", "r"),
             (232, "lado derecho:", "(1−R_{r}) I_{0} − σεT_{s}^{4}", "= +7.1×10^{8} W/m²", "v")]
    for y, rot, expr, valor, clase in filas:
        p.append(T(20, y, rot, "t n"))
        p.append(T(130, y, expr, "t"))
        p.append(T(W - 14, y, valor, f"t n {clase}", "end"))
    p.append(f'<line x1="20" y1="252" x2="{W - 14}" y2="252" class="sep"/>')
    p.append(T(W / 2, 282, "−7.1×10^{8}  ≠  +7.1×10^{8}: los dos lados tienen signo opuesto", "t n r", "middle"))
    p.append(T(W / 2, 304, "La ecuación solo cuadra si x se mide desde la superficie hacia adentro.", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


def energia():
    H = 290
    p = [inicio(H, "Balance de energía: del arco llega el 100 por ciento, pero la barra recibe el 100 por ciento por la superficie más el 5.4 por ciento en volumen.")]
    x0, escala = 150, 2.9          # 100 % = 290 px
    p.append(T(20, 22, "Balance de energía en una barra de 1 cm", "t n"))
    # lo que llega
    p.append(T(20, 62, "llega del arco", "t"))
    p.append(f'<rect x="{x0}" y="46" width="{100 * escala}" height="24" fill="{CALOR}" opacity=".85"/>')
    p.append(T(x0 + 100 * escala + 6, 63, "100 %", "t n"))
    # lo que recibe la barra según Wu
    p.append(T(20, 122, "recibe la barra", "t"))
    p.append(T(20, 138, "según Wu", "t c g"))
    p.append(f'<rect x="{x0}" y="110" width="{100 * escala}" height="24" fill="{CALOR}" opacity=".85"/>')
    p.append(f'<rect x="{x0 + 100 * escala}" y="110" width="{5.4 * escala}" height="24" fill="{ROJO}"/>')
    p.append(T(x0 + 100 * escala + 5.4 * escala + 6, 127, "105.4 %", "t n r"))
    p.append(T(x0 + 50 * escala, 154, "superficie, Ec. 2.4: 100 %", "t c", "middle"))
    p.append(f'<line x1="{x0 + 102.7 * escala}" y1="136" x2="{x0 + 102.7 * escala}" y2="176" stroke="{ROJO}" stroke-width="1"/>')
    p.append(T(x0 + 102.7 * escala, 190, "volumen, Ec. 2.3: +5.4 %", "t c r", "middle"))
    p.append(f'<line x1="20" y1="212" x2="{W - 14}" y2="212" class="sep"/>')
    p.append(T(W / 2, 238, "La barra recibe más energía de la que llega: sobra un 5.4 %.", "t n r", "middle"))
    p.append(T(W / 2, 260, "Con una barra de 3 cm sobra un 15.5 %.", "t c g", "middle"))
    p.append('</svg>')
    return "".join(p)


for nombre, f in [("paso3_error_absorcion", absorcion), ("paso3_error_signo", signo), ("paso3_error_energia", energia)]:
    open(os.path.join(AQUI, nombre + ".svg"), "w", encoding="utf-8").write(f())
print("ok")


# ---- Versión animada de la absorción (la página la usa en lugar del SVG fijo) ----
def absorcion_animada():
    base = absorcion().replace('<svg viewBox', '<svg class="e1-svg" viewBox', 1)
    estilo = ('<style>.e1{display:flex;flex-direction:column;gap:8px;margin:4px 0}'
              '.e1-svg{width:100%;height:auto;border:1px solid var(--linea,#dde2ea);border-radius:6px}'
              '.e1 figcaption{font-size:.85rem;color:var(--tenue,#5b6575)}'
              '.e1-ctrl button{font:inherit;font-size:.85rem;color:var(--acento,#1f4f9a);background:var(--hoja,#fff);'
              'border:1px solid var(--acento,#1f4f9a);border-radius:4px;padding:4px 12px;cursor:pointer}</style>')
    js = r'''<script>
(function () {
  const svg = document.querySelector(".e1-svg"); if (!svg) return;
  const NS = "http://www.w3.org/2000/svg", X0 = 24, X1 = 380, ALTO = 74;
  // [centro vertical de la barra, ancho de la banda en la cola relativo a la superficie, color]
  const casos = [[14 + 30 + ALTO / 2, 0.35, "#c8442a"], [186 + 30 + ALTO / 2, 1.95, "#b3261e"]];
  const capa = document.createElementNS(NS, "g"); svg.appendChild(capa);
  let paquetes = [], corriendo = !window.matchMedia("(prefers-reduced-motion: reduce)").matches, previo = null, reloj = 0;
  const boton = document.getElementById("e1-play");
  function nuevo() {
    casos.forEach(([ym, f, color]) => {
      const c = document.createElementNS(NS, "circle");
      c.setAttribute("fill", "#ffffff"); c.setAttribute("stroke", color); c.setAttribute("stroke-width", "1.5"); capa.appendChild(c);
      paquetes.push({ c, ym, f, x: X1, dy: (Math.random() - .5) });
    });
  }
  function paso(ts) {
    if (previo !== null && corriendo) {
      const dt = (ts - previo) / 1000; reloj += dt;
      if (reloj > .35) { reloj = 0; nuevo(); }
      paquetes = paquetes.filter(p => {
        p.x -= 90 * dt;
        const u = (X1 - p.x) / (X1 - X0);            // 0 en la superficie, 1 en la cola
        const g = 1 + (p.f - 1) * u;                  // intensidad relativa (igual que la banda)
        p.c.setAttribute("cx", p.x); p.c.setAttribute("cy", p.ym + p.dy * 30 * g);
        p.c.setAttribute("r", (5 * g).toFixed(2)); p.c.setAttribute("opacity", Math.min(1, .35 + .65 * g / 1.95).toFixed(2));
        if (p.x <= X0) { p.c.remove(); return false; }
        return true;
      });
    }
    previo = ts; requestAnimationFrame(paso);
  }
  boton.addEventListener("click", () => { corriendo = !corriendo; boton.textContent = corriendo ? "Pausar" : "Reproducir"; });
  boton.textContent = corriendo ? "Pausar" : "Reproducir";
  if (!corriendo) for (let k = 0; k < 10; k++) { nuevo(); paquetes.slice(-2).forEach(p => p.x = X1 - k * 34); }
  requestAnimationFrame(paso);
})();
</script>'''
    pie = ('<figcaption>Paquetes de energía que entran por la superficie y avanzan hacia la cola. Con la Ec. 2.2 se achican: '
           'el material absorbe energía en el camino. Con la Ec. 2.1 tal como está escrita crecen: aparecería energía que no entró.</figcaption>')
    return (estilo + '<figure class="e1">' + base + '<div class="e1-ctrl"><button id="e1-play" type="button">Pausar</button></div>'
            + pie + '</figure>' + js)


open(os.path.join(AQUI, "paso3_error_absorcion.html"), "w", encoding="utf-8").write(absorcion_animada())
print("animación ok")

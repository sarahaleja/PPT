"""Genera el diagrama de anatomía de la barra (Paso 1): fragmento HTML interactivo y SVG fijo para GitHub.

Muestra dónde actúa cada propiedad de la Tabla 2.1 de Wu et al. (2025) y en qué ecuación entra.
Al pasar el cursor sobre una etiqueta se resalta la zona de la barra a la que corresponde.
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 760, 400
X0, XI, XS = 70, 400, 520      # cola, interfaz sólido-fundido, superficie
Y0, Y1 = 150, 250              # borde superior e inferior de la barra
YM = (Y0 + Y1) // 2

# (zona, x del ancla en la barra, y del ancla, x de la etiqueta, y de la etiqueta, alineación, línea 1, línea 2)
ETIQUETAS = [
    ("solido", 235, Y0, 235, 70, "middle", "Sólido: ρ{c}, C{c}, λ{c}", "conducción, Ec. 2.3"),
    ("interfaz", XI, Y0, XI, 34, "middle", "Interfaz: ρ{m}, H{m}", "frente de fusión, Ecs. 2.11–2.12"),
    ("superficie", XS, Y0, 610, 70, "start", "Superficie: ε, R{r}", "fronteras, Ecs. 2.4 y 2.10"),
    ("fundido", 460, Y1, 460, 300, "middle", "Fundido: ρ{a}, C{a}, λ{a} · A{p}, B{p}, H{p}", "Ecs. 2.7, 2.8 y 2.15"),
    ("recesion", XS, Y1, 640, 340, "start", "Recesión: ṁ / ρ{ref}", "Ec. 2.14"),
    ("cola", X0, Y1, X0, 300, "start", "Cola adiabática", "Ec. 2.5"),
]


def sub(t):
    """Convierte X{y} en X con subíndice y."""
    return re.sub(r"\{([^}]+)\}", r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', t)


def svg(estatico):
    clase = "" if estatico else ' class="a1-svg"'
    partes = [f'<svg viewBox="0 0 {W} {H}"{clase} role="img" xmlns="http://www.w3.org/2000/svg" '
              'aria-label="Anatomía de la barra de PTFE: el sólido usa ρc, Cc y λc; la interfaz, ρm y Hm; el fundido, ρa, Ca, λa y la cinética; '
              'la superficie, ε y Rr; la recesión se calcula con ρref.">']
    partes.append('<defs><marker id="a1-punta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                  '<path d="M0,0 L10,5 L0,10 z" class="a1-relleno"/></marker>'
                  '<linearGradient id="a1-calor" x1="0" x2="1"><stop offset="0" stop-color="#f0c478"/><stop offset="1" stop-color="#c8442a"/></linearGradient>'
                  '<radialGradient id="a1-arco" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#cfe3ff" stop-opacity=".95"/>'
                  '<stop offset="60%" stop-color="#7fb0f0" stop-opacity=".45"/><stop offset="100%" stop-color="#7fb0f0" stop-opacity="0"/></radialGradient></defs>')
    if estatico:
        partes.append('<rect width="100%" height="100%" fill="#ffffff"/>')
    # electrodos y arco
    partes.append(f'<rect x="{XS - 6}" y="{Y0 - 30}" width="200" height="14" rx="2" class="a1-electrodo"/>')
    partes.append(f'<rect x="{XS - 6}" y="{Y1 + 16}" width="200" height="14" rx="2" class="a1-electrodo"/>')
    partes.append(f'<ellipse cx="{XS + 80}" cy="{YM}" rx="80" ry="{(Y1 - Y0) // 2 + 14}" fill="url(#a1-arco)"/>')
    partes.append(f'<text x="{XS + 150}" y="{YM + 4}" class="a1-txt" text-anchor="middle">arco</text>')
    # zonas de la barra
    partes.append(f'<rect data-z="solido" x="{X0}" y="{Y0}" width="{XI - X0}" height="{Y1 - Y0}" class="a1-zona a1-solido"/>')
    partes.append(f'<rect data-z="fundido" x="{XI}" y="{Y0}" width="{XS - XI}" height="{Y1 - Y0}" class="a1-zona" fill="url(#a1-calor)"/>')
    partes.append(f'<line data-z="interfaz" x1="{XI}" y1="{Y0}" x2="{XI}" y2="{Y1}" class="a1-linea a1-discontinua"/>')
    partes.append(f'<line data-z="superficie" x1="{XS}" y1="{Y0}" x2="{XS}" y2="{Y1}" class="a1-linea a1-gruesa"/>')
    partes.append(f'<line data-z="cola" x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" class="a1-linea a1-gruesa"/>')
    partes.append(f'<rect x="{X0}" y="{Y0}" width="{XS - X0}" height="{Y1 - Y0}" class="a1-borde"/>')
    partes.append(f'<text x="{X0 + 12}" y="{Y0 + 22}" class="a1-txt a1-oscuro">PTFE sólido</text>')
    partes.append(f'<text x="{XI + 10}" y="{Y0 + 22}" class="a1-txt a1-oscuro">fundido</text>')
    # flujo de entrada y radiación
    partes.append(f'<line x1="{XS + 4}" y1="{Y0 + 12}" x2="{XS + 40}" y2="{Y0 + 12}" class="a1-flecha a1-tenue" marker-end="url(#a1-punta)"/>')
    partes.append(f'<text x="{XS + 46}" y="{Y0 + 16}" class="a1-txt a1-chico">' + sub("σεT{s}⁴") + '</text>')
    for y in range(Y0 + 36, Y1 - 10, 22):
        partes.append(f'<line x1="{XS + 52}" y1="{y}" x2="{XS + 10}" y2="{y}" class="a1-flecha" marker-end="url(#a1-punta)"/>')
    partes.append(f'<text x="{XS + 30}" y="{Y1 - 2}" class="a1-txt a1-chico" text-anchor="middle">' + sub("(1−R{r}) I{0}") + '</text>')
    # absorción en volumen, casi nula
    partes.append(f'<line x1="{XS - 6}" y1="{Y1 - 16}" x2="{XI + 20}" y2="{Y1 - 16}" class="a1-absorcion" marker-end="url(#a1-punta)"/>')
    partes.append(f'<text x="{(XI + XS) / 2 + 6}" y="{Y1 - 24}" class="a1-txt a1-chico a1-oscuro" text-anchor="middle">absorción α ≈ 0</text>')
    # etiquetas con línea guía
    for z, ax, ay, lx, ly, anc, l1, l2 in ETIQUETAS:
        arriba = ly < ay
        y_linea = ly + 26 if arriba else ly - 16
        foco = "" if estatico else ' tabindex="0"'
        partes.append(f'<g class="a1-etiqueta" data-z="{z}"{foco}>'
                      f'<rect x="{lx - (0 if anc == "start" else 120)}" y="{ly - 16}" width="240" height="38" fill="transparent"/>'
                      f'<line x1="{ax}" y1="{ay}" x2="{lx}" y2="{y_linea}" class="a1-guia"/>'
                      f'<text x="{lx}" y="{ly}" class="a1-txt a1-negrita" text-anchor="{anc}">{sub(l1)}</text>'
                      f'<text x="{lx}" y="{ly + 16}" class="a1-txt a1-chico a1-tenue-txt" text-anchor="{anc}">{l2}</text></g>')
    partes.append('</svg>')
    return "".join(partes)


CSS = '''<style>
.a1 { display: flex; flex-direction: column; gap: 8px; margin: 4px 0; }
.a1-svg { width: 100%; height: auto; background: var(--hoja, #fff); border: 1px solid var(--linea, #dde2ea); border-radius: 6px; }
.a1 figcaption { font-size: .85rem; color: var(--tenue, #5b6575); }
.a1-txt { font: 13px sans-serif; fill: var(--tinta, #1b2330); }
.a1-chico { font-size: 11.5px; }
.a1-negrita { font-weight: bold; }
.a1-tenue-txt { fill: var(--tenue, #5b6575); }
.a1-oscuro { fill: #1b2330; }
.a1-solido { fill: #e8ecf2; }
.a1-zona { transition: opacity .15s; }
.a1-borde { fill: none; stroke: var(--tinta, #1b2330); stroke-width: 1.5; }
.a1-linea { stroke: var(--tinta, #1b2330); }
.a1-discontinua { stroke-width: 1.5; stroke-dasharray: 5 4; }
.a1-gruesa { stroke-width: 2; }
.a1-electrodo { fill: var(--tenue, #5b6575); opacity: .5; }
.a1-flecha { stroke: var(--acento, #1f4f9a); stroke-width: 2; }
.a1-relleno { fill: var(--acento, #1f4f9a); }
.a1-tenue { opacity: .6; }
.a1-absorcion { stroke: #1b2330; stroke-width: 1; stroke-dasharray: 2 3; opacity: .7; }
.a1-mono { fill: var(--acento, #1f4f9a); opacity: .7; }
.a1-guia { stroke: var(--tenue, #5b6575); stroke-width: 1; }
.a1-etiqueta { cursor: default; outline: none; }
.a1-svg.a1-hay-activa .a1-zona:not(.a1-activa), .a1-svg.a1-hay-activa .a1-etiqueta:not(.a1-activa) { opacity: .3; }
.a1-svg .a1-activa.a1-linea { stroke: var(--acento, #1f4f9a); stroke-width: 4; }
</style>'''

JS = '''<script>
(function () {
  const svg = document.querySelector(".a1-svg"); if (!svg) return;
  function activar(z) {
    svg.classList.toggle("a1-hay-activa", !!z);
    svg.querySelectorAll("[data-z]").forEach(el => el.classList.toggle("a1-activa", el.dataset.z === z));
  }
  svg.querySelectorAll(".a1-etiqueta").forEach(g => {
    g.addEventListener("pointerenter", () => activar(g.dataset.z));
    g.addEventListener("focus", () => activar(g.dataset.z));
    g.addEventListener("pointerleave", () => activar(null));
    g.addEventListener("blur", () => activar(null));
  });
})();
</script>'''

PIE = ('<figcaption>Cada propiedad de la Tabla 2.1 actúa en una zona distinta de la barra. '
       'Pasa el cursor sobre una etiqueta para resaltar su zona. La absorción en volumen es casi nula: '
       'el calor entra por la superficie.</figcaption>')

frag = CSS + '<figure class="a1">' + svg(False) + PIE + '</figure>' + JS
open(os.path.join(AQUI, "paso1_anatomia.html"), "w", encoding="utf-8").write(frag)

estilo_fijo = ('<style>.a1-txt{font:13px sans-serif;fill:#1b2330}.a1-chico{font-size:11.5px}.a1-negrita{font-weight:bold}'
               '.a1-tenue-txt{fill:#5b6575}.a1-oscuro{fill:#1b2330}.a1-solido{fill:#e8ecf2}.a1-borde{fill:none;stroke:#1b2330;stroke-width:1.5}'
               '.a1-linea{stroke:#1b2330}.a1-discontinua{stroke-width:1.5;stroke-dasharray:5 4}.a1-gruesa{stroke-width:2}'
               '.a1-electrodo{fill:#5b6575;opacity:.5}.a1-flecha{stroke:#1f4f9a;stroke-width:2}.a1-relleno{fill:#1f4f9a}.a1-tenue{opacity:.6}'
               '.a1-absorcion{stroke:#1b2330;stroke-width:1;stroke-dasharray:2 3;opacity:.7}.a1-mono{fill:#1f4f9a;opacity:.7}'
               '.a1-guia{stroke:#5b6575;stroke-width:1}</style>')
fijo = svg(True).replace("</defs>", "</defs>" + estilo_fijo, 1)
open(os.path.join(AQUI, "paso1_anatomia.svg"), "w", encoding="utf-8").write(fijo)
print("ok")

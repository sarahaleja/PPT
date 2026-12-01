"""Convierte un documento .md en formato de hoja dividida en una página HTML.

Uso:
    pip install markdown
    python3 scripts/md_a_html.py docs/modelo_wu paginas/modelo_wu.html

La página resultante se ve igual que la versión publicada en el chat y se
puede abrir en el navegador o publicar con GitHub Pages. El estilo está en
scripts/hoja.css. Hay que volver a ejecutar este script cada vez que cambie
el .md, para que la página quede igual al documento.
"""
import os, re, sys, html, unicodedata

def slug(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")
import markdown

args = [a for a in sys.argv[1:] if not a.startswith("--")]
src, salida = args[0], args[1]
fragmento = open(args[2], encoding="utf-8").read() if len(args) > 2 else ""
sin_envoltura = "--sin-envoltura" in sys.argv
if os.path.isdir(src):   # documento partido: se concatenan las partes en orden (scripts/partir_docs.py)
    md = "".join(open(os.path.join(src, f), encoding="utf-8").read() for f in sorted(os.listdir(src)) if f.endswith(".md"))
else:
    md = open(src, encoding="utf-8").read()
# las anclas <a id="..."></a> solo sirven para la vista de GitHub; en la página el id lo lleva cada sección
md = re.sub(r'^<a id="[^"]+"></a>\s*$', "", md, flags=re.M)
import os
estilo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hoja.css"), encoding="utf-8").read()

# --- proteger matemáticas ---
math = []
def guardar(m):
    t = m.group(0).replace("<", r"\lt ").replace(">", r"\gt ")
    math.append(t)
    return f"@@M{len(math)-1}@@"
def proteger(t):
    t = re.sub(r"\$\$.+?\$\$", guardar, t, flags=re.S)
    t = re.sub(r"(?<!\$)\$(?!\$)[^$\n]+?\$", guardar, t)
    return t
def restaurar(t):
    return re.sub(r"@@M(\d+)@@", lambda m: html.escape(math[int(m.group(1))], quote=False), t)
def decorar(h):
    # sello de estado: un párrafo "**Estado: Correcto|Ambiguo|Error**"
    def sello(m):
        cat = m.group(1).strip()
        if cat.startswith("Inconsistencia") or cat == "Error":
            clase = "error"
        elif cat.startswith(("Consistencia", "Correcto")):
            clase = "correcto"
        elif cat.startswith(("Supuesto", "Limitación")):
            clase = "supuesto"
        else:
            clase = "ambiguo"
        return f'<p class="sello sello-{clase}">{cat}</p>'
    h = re.sub(r"<p><strong>(?:Estado|Clasificación):\s*([^<]+)</strong></p>", sello, h)
    # botones: enlaces cuyo texto empieza por "Ver corrección" o "Ver simulación"
    h = re.sub(r'<a href="([^"]+)">(Ver (?:corrección|simulación)[^<]*)</a>',
               r'<a class="boton" href="\1">\2</a>', h)
    # enlaces entre documentos: apuntan a la página generada, no al .md
    h = h.replace('href="02_correcciones.md', 'href="correcciones.html').replace('href="01_modelo_wu.md', 'href="modelo_wu.html').replace('href="03_fisica_material.md', 'href="fisica_material.html').replace('href="04_acople.md', 'href="acople.html')
    # animaciones: una imagen ../animaciones/NOMBRE.svg se reemplaza por NOMBRE.html si existe
    def animar(m):
        frag = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "animaciones", m.group(1) + ".html")
        return open(frag, encoding="utf-8").read() if os.path.exists(frag) else m.group(0)
    h = re.sub(r'<p><img alt="[^"]*" src="\.\./animaciones/([\w-]+)\.svg" ?/?></p>', animar, h)
    return h
def md2h(t):
    return decorar(restaurar(markdown.markdown(proteger(t.strip()), extensions=["tables", "sane_lists"])))

# --- separar secciones ---
partes = re.split(r"^## ", md, flags=re.M)
cabecera, secciones = partes[0], partes[1:]

def envolver_tablas(h):
    return re.sub(r"(<table>.*?</table>)", r'<div class="tabla">\1</div>', h, flags=re.S)

def fila(res, nota):
    res_h = envolver_tablas(md2h(res))
    nota_txt = nota.strip()
    if nota_txt.startswith("*") and "no hay suposiciones" in nota_txt or "Fila de definiciones" in nota_txt:
        return f'<div class="fila"><div class="res">{res_h}</div><div class="nota sin"><p class="vacia">{md2h(nota_txt)[3:-4]}</p></div></div>'
    return f'<div class="fila"><div class="res">{res_h}</div><div class="nota">{envolver_tablas(md2h(nota_txt))}</div></div>'

def resultado(bloque):
    lineas = [l[1:].strip() for l in bloque.strip().splitlines() if l.startswith(">")]
    lineas = [l for l in lineas if l]
    res = next((l for l in lineas if l.startswith(("**Resultado", "**Síntesis"))), "")
    sig = next((l for l in lineas if "Con este resultado" in l or "Implicación para el paso siguiente" in l
                or l.startswith("**Vacío que cierra")), "")
    etq_sig = "Vacío que cierra" if sig.startswith("**Vacío que cierra") else "Implicación para el paso siguiente"
    res = re.sub(r"^\*\*(Resultado|Síntesis)[^*]*:\*\*\s*", "", res)
    sig = re.sub(r"^\*\*(Con este resultado →|Implicación para el paso siguiente:?|Vacío que cierra:?)\*\*\s*", "", sig)
    if not res and not sig:
        return ""
    return ('<div class="resultado"><div><b class="etq">Síntesis</b>'
            f'<div class="valor">{md2h(res)}</div></div>'
            f'<div class="sig"><b class="etq">{etq_sig}</b>{md2h(sig)}</div></div>')

out = []
for sec in secciones:
    titulo, _, cuerpo = sec.partition("\n")
    titulo = titulo.strip()
    cuerpo = cuerpo.replace("\n---\n", "\n").strip()
    if cuerpo.endswith("---"):
        cuerpo = cuerpo[:-3]
    ident = slug(re.split(r"[—:]", titulo)[0])

    if titulo.startswith("Cómo leer"):
        out.append('<section class="leyenda" aria-label="Cómo leer"><div><b>Formulación original</b><span>Lo que plantea Wu et al. en ese paso, qué significa cada término y para qué sirve en el paso siguiente.</span></div>'
                   '<div class="l-nota"><b>Evaluación</b><span>Supuestos, condiciones de frontera y verificación (algebraica, dimensional o numérica). Estado: Correcto, Ambiguo o Error. Si hay error, enlace a su corrección.</span></div></section>')
        seq = re.search(r"\*\*Secuencia:\*\*(.*)", cuerpo).group(1)
        chips = "".join(f'<a href="#{slug(c.split("(")[0])}">{html.escape(c.strip())}</a><i>→</i>' for c in seq.split("→"))
        out.append(f'<nav class="flujo" aria-label="Secuencia">{chips[:-8]}</nav>')
        continue
    if titulo.startswith("Animación"):
        out.append(fragmento if fragmento else f'<section class="resumen" id="{ident}"><h2>{html.escape(titulo)}</h2>{md2h(cuerpo)}</section>')
        continue
    if titulo.startswith(("Resumen", "Referencias")):
        out.append(f'<section class="resumen" id="{ident}"><h2>{html.escape(titulo)}</h2>{envolver_tablas(md2h(cuerpo))}</section>')
        continue

    m = re.match(r"(Paso \d+|C\d+)\s*[—:]\s*(.*)", titulo)
    if m:
        eyebrow, h2 = m.group(1), m.group(2)
        if eyebrow.startswith("C"):
            ident, eyebrow = eyebrow.lower(), "Corrección " + eyebrow
    else:
        eyebrow, h2 = ("Sección" if re.search("fisica_material|acople", sys.argv[2]) else "Datos de entrada"), titulo
    # Cada fila del paso es un bloque "### Título" con dos subsecciones:
    # "#### Ecuaciones de partida" (columna izquierda) y "#### Estado y análisis" (derecha).
    # El cierre del paso es la cita final "> **Resultado ...".
    mm = re.search(r"\n> \*\*(Resultado|Síntesis)", cuerpo)
    despues = cuerpo[mm.start() + 1:] if mm else ""
    cuerpo = cuerpo[:mm.start()] if mm else cuerpo
    bloques = re.split(r"^### ", "\n" + cuerpo, flags=re.M)
    antes, bloques = bloques[0], bloques[1:]
    cab = []
    for p in [x.strip() for x in antes.strip().split("\n\n") if x.strip()]:
        if p.startswith(("**Pregunta", "**Objetivo")):
            cab.append(f'<p class="pregunta">{md2h(p)[3:-4]}</p>')
        elif p.startswith(("**Viene", "**Referencia en el modelo original", "Cálculo")):
            cab.append(f'<p class="viene">{md2h(p)[3:-4]}</p>')
        else:
            cab.append(f'<div class="aclara">{md2h(p)}</div>')
    filas = []
    etiquetas = ["Formulación original", "Evaluación"]
    for b in bloques:
        nombre, _, contenido = b.partition("\n")
        # las dos subsecciones "#### ..." de cada bloque son las dos columnas; sus títulos rotulan las columnas
        partes = re.split(r"^#### (.+)$", contenido, flags=re.M)
        if len(partes) >= 5:
            etiquetas = [partes[1].strip(), partes[3].strip()]
            izq, der = partes[2].strip(), partes[4].strip()
        else:
            izq, der = contenido.strip(), ""
        filas.append(fila(f"**{nombre.strip()}**\n\n{izq}", der))
    num = eyebrow.split()[-1] if m else "P"
    out.append(f'<article class="paso" id="{ident}"><div class="paso-cab"><div class="eyebrow">{eyebrow}</div><h2>{html.escape(h2)}</h2>{"".join(cab)}</div>' +
               (f'<div class="colcab"><div>{etiquetas[0]}</div><div>{etiquetas[1]}</div></div>' if filas else "") + f'{"".join(filas)}{resultado(despues)}</article>')

# --- cabecera del documento ---
cab_lineas = cabecera.strip().splitlines()
titulo_doc = cab_lineas[0].lstrip("# ").strip()
nombre_tab = re.split(r"[—:]", titulo_doc)[0].strip() + " · PPT"
intro_md = "\n".join(l for l in cab_lineas[1:] if not l.startswith("Ecuaciones:") and not l.startswith("**Versión web"))

extra_css = ""
if re.search("fisica_material|acople", sys.argv[2]):
    # física del material y acople: columna de ecuaciones (blanca) más ancha y bloques más holgados
    extra_css = """
@media (min-width: 781px) {
  .colcab, .fila, .resultado { grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); }
}
.res { padding: 26px 32px; font-size: 1.05rem; gap: 14px; }
.nota { padding: 26px 28px; font-size: .97rem; gap: 12px; }
.nota table { font-size: .86rem; }
.colcab div { padding: 10px 32px; }
.resultado > div { padding: 24px 32px; }
.aclara:has(table) { max-width: none; }
"""

pagina = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(nombre_tab)}</title>
<script>
window.MathJax = {{ tex: {{ inlineMath: [['$', '$']], displayMath: [['$$', '$$']] }}, svg: {{ fontCache: 'global' }}, options: {{ enableMenu: false }} }};
</script>
<script src="../vendor/mathjax/tex-svg.js" onerror="var s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js';document.head.appendChild(s);"></script>
<style>{estilo}{extra_css}</style>
</head>
<body>
<main class="doc">
<header class="intro">
  <div class="eyebrow">{"PPT · Física del material del PTFE" if "fisica_material" in sys.argv[2] else "PPT · Acople del modelo de Wu con el material" if "acople" in sys.argv[2] else "PPT · Modelo de ablación del PTFE · Wu et al. (2025)"}</div>
  <h1>{html.escape(titulo_doc)}</h1>
  {md2h(intro_md)}
</header>
{"".join(out)}
</main>
</body>
</html>
"""
if sin_envoltura:
    # versión para incrustar en otra página: sin doctype, html, head ni body
    for etq in ['<!doctype html>\n', '<html lang="es">\n', '<head>\n', '<meta charset="utf-8">\n',
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n',
                '</head>\n', '<body>\n', '</body>\n', '</html>\n']:
        pagina = pagina.replace(etq, "", 1)
    pagina = pagina.replace("</title>", '</title>\n<meta name="claude:viewport-fit-sides" content="cover">', 1)
open(salida, "w", encoding="utf-8").write(pagina)
print("ok", len(out), "bloques;", len(math), "fórmulas")

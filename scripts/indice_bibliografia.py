"""Genera bibliografia/indice.md a partir de las fichas: una fila por entrada de tabla, con su fuente y página."""
import glob, os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
filas = []
for f in sorted(glob.glob(os.path.join(RAIZ, "bibliografia", "fichas", "*.md"))):
    clave = os.path.basename(f)[:-3]; seccion = ""
    for l in open(f, encoding="utf-8"):
        if l.startswith("## "):
            seccion = l[3:].strip()
        elif l.startswith("| ") and not l.startswith("|---") and seccion:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if c[0] in ("Número", "Magnitud", "Resultado"):
                continue
            pag = c[1] if seccion == "Ecuaciones" else c[-1] if seccion.startswith("Condiciones") else c[2]
            filas.append(f"| {c[0]} | {seccion} | `{clave}` | {pag} |")
open(os.path.join(RAIZ, "bibliografia", "indice.md"), "w", encoding="utf-8").write(
    "# Índice bibliográfico (generado por `scripts/indice_bibliografia.py`; no editar)\n\n"
    "Buscar aquí la magnitud o ecuación; abrir el PDF solo en la página indicada.\n\n"
    "| Entrada | Tipo | Ficha | Página |\n|---|---|---|---|\n" + "\n".join(filas) + "\n")
print(len(filas), "entradas")

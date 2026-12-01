"""Parte un documento Markdown por encabezados de nivel 2 sin modificar ningún byte.

Uso: python3 scripts/partir_docs.py docs/01_modelo_wu.md docs/modelo_wu
La concatenación de las partes, en orden alfabético, reproduce exactamente el original.
"""
import os, re, sys, unicodedata

src, dest = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
trozos = re.split(r"(?m)^(?=## )", t)
os.makedirs(dest, exist_ok=True)


def nombre(trozo, i):
    if i == 0:
        return "00_cabecera.md"
    titulo = trozo.splitlines()[0][3:]
    if m := re.match(r"Paso (\d+)", titulo):
        return f"paso{int(m.group(1)):02d}.md"
    if m := re.match(r"C(\d+):", titulo):
        return f"c{int(m.group(1)):02d}.md"
    if titulo.startswith("Referencias"):
        return "zz_referencias.md"
    s = unicodedata.normalize("NFKD", titulo).encode("ascii", "ignore").decode().lower()
    return f"{i:02d}_" + re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:30] + ".md"


nombres = [nombre(tr, i) for i, tr in enumerate(trozos)]
assert len(set(nombres)) == len(nombres) and nombres == sorted(nombres), nombres
for n, tr in zip(nombres, trozos):
    open(os.path.join(dest, n), "w", encoding="utf-8").write(tr)
assert "".join(open(os.path.join(dest, n), encoding="utf-8").read() for n in sorted(nombres)) == t
print(len(nombres), "partes:", " ".join(nombres))

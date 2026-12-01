"""Genera contexto/indice.md: localiza observaciones S, correcciones C, ecuaciones de Wu, diagramas y simulaciones
por archivo y línea, para leer por rango sin abrir documentos completos. Uso: python3 scripts/indice.py"""
import os, re
from collections import defaultdict

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = ["docs/modelo_wu", "docs/correcciones"]
SUELTOS = ["docs/03_fisica_material.md", "docs/04_acople.md"]


def archivos():
    for d in DIRS:
        for f in sorted(os.listdir(os.path.join(RAIZ, d))):
            if f.endswith(".md"):
                yield f"{d}/{f}"
    yield from SUELTOS


obs, corr, secciones, ec_def, ec_cita, figuras = [], [], [], defaultdict(list), defaultdict(set), []
for f in archivos():
    lineas = open(os.path.join(RAIZ, f), encoding="utf-8").read().splitlines()
    actual = None
    for i, l in enumerate(lineas, 1):
        if l.startswith("## "):
            secciones.append((f, i, len(lineas), l[3:]))
        if m := re.match(r"^\*\*(S\d+\.\d+) · (.*)\*\*$", l):
            tit = m.group(2)
            cl = re.search(r"\(([^()]*)\)\s*$", tit)
            actual = {"id": m.group(1), "f": f, "l": i, "tit": tit, "cl": cl.group(1) if cl else "", "vacio": "", "c": set()}
            obs.append(actual)
        elif l.startswith("**S") or l.startswith("### ") or l.startswith("## "):
            actual = None if not l.startswith("**S") else actual
        if actual is not None:
            actual["c"].update(re.findall(r"\bC(\d+)\b", l))
        if l.startswith("Vacío:"):
            for o in reversed(obs):
                if o["f"] == f and not o["vacio"] and o["l"] < i:
                    o["vacio"] = l[6:].strip()
                else:
                    break
        if m := re.match(r"^## (C\d+): (.*)$", l):
            viene = next((x for x in lineas[i:i + 6] if x.startswith("**Viene de:**")), "")
            corr.append((m.group(1), f, i, m.group(2), viene.replace("**Viene de:**", "").strip()))
        for e in re.findall(r"\\text\{\(Ec\. (2\.\d+)\)\}", l):
            ec_def[e].append(f"{f}:{i}")
        for e in re.findall(r"Ecs?\. (2\.\d+)", l):
            ec_cita[e].add(f.split("/")[-1].replace(".md", ""))
        if m := re.search(r"\.\./animaciones/([\w-]+)\.svg", l):
            figuras.append((m.group(1), f, i))
        if m := re.search(r"simulaciones/(\w+\.ipynb)", l):
            figuras.append((m.group(1), f, i))

o = ["# Índice científico (generado por `scripts/indice.py`; no editar a mano)", "",
     "Leer por rango: `sed -n 'A,Bp' archivo` o Read con offset. Las líneas son las del archivo indicado.", "",
     "## Secciones", "", "| Archivo | Línea | Líneas | Título |", "|---|---|---|---|"]
o += [f"| `{f}` | {i} | {n} | {t} |" for f, i, n, t in secciones]
o += ["", "## Observaciones", "", "| Id | Ubicación | Clasificación | Vacío | Correcciones citadas | Título |", "|---|---|---|---|---|---|"]
for x in obs:
    c = ", ".join(f"C{n}" for n in sorted(x["c"], key=int))
    o.append(f"| {x['id']} | `{x['f']}:{x['l']}` | {x['cl']} | {x['vacio']} | {c} | {x['tit']} |")
o += ["", "## Correcciones", "", "| Id | Ubicación | Título | Viene de |", "|---|---|---|---|"]
o += [f"| {c} | `{f}:{i}` | {t} | {v} |" for c, f, i, t, v in corr]
o += ["", "## Ecuaciones de Wu", "", "| Ec. | Formulación transcrita en | Citada en |", "|---|---|---|"]
for e in sorted(set(ec_def) | set(ec_cita), key=lambda s: int(s.split(".")[1])):
    o.append(f"| {e} | {', '.join(f'`{x}`' for x in ec_def.get(e, [])) or 'no aplica'} | {', '.join(sorted(ec_cita.get(e, [])))} |")
o += ["", "## Diagramas y simulaciones", "", "| Recurso | Usado en |", "|---|---|"]
o += [f"| `{r}` | `{f}:{i}` |" for r, f, i in figuras]
open(os.path.join(RAIZ, "contexto", "indice.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print(f"indice: {len(secciones)} secciones, {len(obs)} observaciones, {len(corr)} correcciones, {len(set(ec_def)|set(ec_cita))} ecuaciones, {len(figuras)} recursos")

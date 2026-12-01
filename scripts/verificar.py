"""Verificación determinista de la reorganización y de cualquier cambio posterior.

Uso:
  python3 scripts/verificar.py --referencia      guarda contexto/verificacion_referencia.json con el estado actual
  python3 scripts/verificar.py                    compara el estado actual con la referencia y comprueba enlaces
  python3 scripts/verificar.py --rutas PATRON...   falla si hay cambios (incluidos no rastreados) fuera de los patrones
Sale con código 1 ante cualquier diferencia.
"""
import hashlib, json, os, re, subprocess, sys, fnmatch

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(RAIZ, "contexto", "verificacion_referencia.json")
DOCS = {"modelo_wu": "docs/modelo_wu", "correcciones": "docs/correcciones", "fisica_material": "docs/03_fisica_material.md", "acople": "docs/04_acople.md"}
MONO = {"modelo_wu": "docs/01_modelo_wu.md", "correcciones": "docs/02_correcciones.md", "fisica_material": "docs/03_fisica_material.md", "acople": "docs/04_acople.md"}
PAGINAS = ["paginas/modelo_wu.html", "paginas/correcciones.html", "paginas/fisica_material.html", "paginas/acople.html", "index.html"]


def ruta(p): return os.path.join(RAIZ, p)
def sha(b): return hashlib.sha256(b).hexdigest()


def fuente(nombre):
    """Texto Markdown de un documento: concatenación de sus partes si está partido; si no, el archivo único."""
    d = ruta(DOCS[nombre])
    if os.path.isdir(d):
        return "".join(open(os.path.join(d, f), encoding="utf-8").read() for f in sorted(os.listdir(d)) if f.endswith(".md"))
    return open(ruta(MONO[nombre]), encoding="utf-8").read()


def huella_cientifica(t):
    """Elementos que no deben cambiar sin autorización (condición C-5)."""
    return {
        "ecuaciones": sorted(re.findall(r"\$\$.*?\$\$", t, re.S)),
        "numeros_con_unidad": sorted(re.findall(r"\d[\d.,×⁻¹²³⁴⁵⁶⁷⁸⁹⁰\-]*\s?(?:K|µm|nm|µs|J/kg|J/m²|W/m²|W/m³|kg/m³|kg/\(m²·s\)|µg|m/s|nH|%)", t)),
        "observaciones": sorted(re.findall(r"^\*\*S\d+\.\d+ · .*$", t, re.M)),
        "correcciones": sorted(re.findall(r'<a id="c\d+"></a>', t)),
    }


def estado():
    e = {"fuentes": {}, "paginas": {}, "conteos": {}}
    for n in DOCS:
        t = fuente(n)
        e["fuentes"][n] = sha(t.encode())
        h = huella_cientifica(t)
        e["conteos"][n] = {k: len(v) for k, v in h.items()}
        e["conteos"][n]["huella"] = sha(json.dumps(h, ensure_ascii=False).encode())
    for p in PAGINAS:
        e["paginas"][p] = sha(open(ruta(p), "rb").read())
    return e


def enlaces():
    """Cada href interno de las páginas debe existir; cada ancla #id debe existir en su página de destino."""
    errores = []
    ids = {}
    for p in PAGINAS:
        h = open(ruta(p), encoding="utf-8").read()
        ids[p] = set(re.findall(r'id="([^"]+)"', h))
    for p in PAGINAS:
        h = open(ruta(p), encoding="utf-8").read()
        base = os.path.dirname(p)
        for href in re.findall(r'(?:href|src)="([^"]+)"', h):
            if re.match(r"^(https?:|mailto:|data:)", href):
                continue
            destino, _, ancla = href.partition("#")
            dp = os.path.normpath(os.path.join(base, destino)) if destino else p
            if destino and not os.path.exists(ruta(dp)):
                errores.append(f"{p}: no existe {href}")
            elif ancla and dp in ids and ancla not in ids[dp]:
                errores.append(f"{p}: ancla inexistente {href}")
    return errores


def duplicados_memoria():
    """Condición C-3: ninguna línea de más de 60 caracteres aparece en dos archivos de contexto/memoria/."""
    vistos, dup = {}, []
    d = ruta("contexto/memoria")
    for f in sorted(os.listdir(d)):
        for l in open(os.path.join(d, f), encoding="utf-8"):
            l = l.strip()
            if len(l) > 60:
                if l in vistos and vistos[l] != f:
                    dup.append(f"línea duplicada en {vistos[l]} y {f}: {l[:50]}...")
                vistos.setdefault(l, f)
    return dup


def cambios_fuera(patrones):
    out = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"], cwd=RAIZ).decode()
    malos = []
    for l in out.splitlines():
        f = l[3:].split(" -> ")[-1]
        if not any(fnmatch.fnmatch(f, pat) for pat in patrones):
            malos.append(f)
    return malos


if __name__ == "__main__":
    if "--referencia" in sys.argv:
        json.dump(estado(), open(REF, "w"), indent=1, ensure_ascii=False)
        print("referencia guardada:", REF); sys.exit(0)
    if "--rutas" in sys.argv:
        malos = cambios_fuera(sys.argv[sys.argv.index("--rutas") + 1:])
        print("\n".join("fuera de ruta: " + m for m in malos) or "rutas: ok"); sys.exit(1 if malos else 0)
    ref, act, fallos = json.load(open(REF)), estado(), []
    for grupo in ("fuentes", "paginas", "conteos"):
        for k, v in ref[grupo].items():
            if act[grupo].get(k) != v:
                fallos.append(f"{grupo}/{k}: {v} != {act[grupo].get(k)}")
    fallos += enlaces() + duplicados_memoria()
    for k, v in act["conteos"].items():
        print(f"{k:16s} " + "  ".join(f"{a}={b}" for a, b in v.items() if a != "huella"))
    print("\n".join(fallos) if fallos else "verificación: sin diferencias; enlaces internos: ok")
    sys.exit(1 if fallos else 0)

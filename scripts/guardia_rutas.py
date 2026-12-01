"""Hook PreToolUse por agente: bloquea Edit, Write y NotebookEdit fuera de las rutas permitidas.

Uso en el frontmatter del agente: command: python3 scripts/guardia_rutas.py 'docs/**' 'otra/ruta/**'
Lee el evento JSON por stdin; sale con código 2 (bloqueo) si el archivo destino no coincide con ningún patrón.
No restringe Bash: esa limitación está documentada en contexto/memoria/decisiones.md (D-4).
"""
import fnmatch, json, os, sys

evento = json.load(sys.stdin)
entrada = evento.get("tool_input", {})
destino = entrada.get("file_path") or entrada.get("notebook_path") or ""
if not destino:
    sys.exit(0)
raiz = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
rel = os.path.relpath(os.path.abspath(destino), raiz)
if any(fnmatch.fnmatch(rel, p) for p in sys.argv[1:]):
    sys.exit(0)
print(f"Bloqueado: {rel} está fuera de las rutas de este agente ({', '.join(sys.argv[1:])}).", file=sys.stderr)
sys.exit(2)

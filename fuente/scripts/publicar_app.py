"""Publica la agenda como app en GitHub Pages: https://emilioah02.github.io/agenda-clases/

El repositorio agenda-clases es PÚBLICO (Emilio lo pidió así el 14-dic-2026). Lleva la agenda, el resumen de
Algebraix (solo cantidades y títulos de actividades, nunca alumnos ni notas) y el código que la genera.
Nunca van ahí ACCESOS.local.md, data/ ni nada con alumnos: por eso se copia una lista cerrada de archivos.
  python scripts/publicar_app.py            # después de cambiar la agenda
guia_diaria.py llama a publica_estado() en cada revisión.
"""
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCAL = pathlib.Path.home() / "projects" / "personal" / "agenda-clases"
FUENTE = ["agenda/plantilla.html", "scripts/build_agenda.py", "scripts/plan_ciclo.py", "scripts/monitor_algebraix.py",
          "scripts/guia_diaria.py", "scripts/publicar_app.py"]
PERMITIDOS = {"index.html", "sw.js", "manifest.webmanifest", "README.md", "icono-192.png", "icono-512.png", "estado.json", "version.json",
              "fuente", ".nojekyll"}
CABEZA = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icono-192.png"><link rel="apple-touch-icon" href="icono-192.png">
<meta name="theme-color" content="#1d5c4c"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Agenda"><meta name="robots" content="noindex,nofollow">
<script>
// Versión instalable: lee el resumen de Algebraix de estado.json y se recarga sola si hay agenda nueva.
window.agendaApp = {
  version: "__VERSION__",
  estado: function(){ return fetch("estado.json", {cache:"no-cache"}).then(function(r){ if (!r.ok) throw 0; return r.text(); }); },
  hayNueva: function(){ return fetch("version.json", {cache:"no-cache"}).then(function(r){ return r.json(); })
    .then(function(v){ return v.version !== window.agendaApp.version; }); }
};
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function(){});
</script>
"""


def git(*a):
    r = subprocess.run(["git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", *a], cwd=LOCAL, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=120, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if r.returncode:
        raise RuntimeError(f"git {a[0]}: {(r.stderr or r.stdout).strip()[-200:]}")
    return r.stdout


def sube(mensaje):
    sobra = {p.name for p in LOCAL.iterdir()} - PERMITIDOS - {".git"}
    if sobra:
        raise RuntimeError(f"archivos que no deben publicarse: {sobra}")
    git("add", "-A")
    if git("status", "--porcelain").strip():
        git("commit", "-m", mensaje)
    git("push", "origin", "main")


def publica_estado(compacto):
    (LOCAL / "estado.json").write_text(compacto, encoding="utf-8")
    sube("Actualiza estado de Algebraix")


def main():
    import guia_diaria as g
    import plan_ciclo
    html = (ROOT / "agenda" / "index.html").read_text(encoding="utf-8")
    html = html.replace(json.dumps(plan_ciclo.MAT, ensure_ascii=False)[1:-1].replace("\\\\", "\\\\"), "tu carpeta de presentaciones")
    if pathlib.Path.home().name in html:
        raise RuntimeError("la agenda trae una ruta de la computadora")
    version = hashlib.sha256(html.encode()).hexdigest()[:12]
    html = html.replace("</title>", "</title>\n" + CABEZA.replace("__VERSION__", version), 1)
    for f in (ROOT / "app").iterdir():
        shutil.copy2(f, LOCAL / f.name)
    (LOCAL / "index.html").write_text(html, encoding="utf-8")
    (LOCAL / "version.json").write_text(json.dumps({"version": version}), encoding="utf-8")
    (LOCAL / ".nojekyll").write_text("", encoding="utf-8")
    for x in ["agenda.json"]:
        (LOCAL / x).unlink(missing_ok=True)
    for f in FUENTE:
        destino = LOCAL / "fuente" / f
        destino.parent.mkdir(parents=True, exist_ok=True)
        texto = (ROOT / f).read_text(encoding="utf-8").replace(plan_ciclo.MAT, "C:\\ruta\\de\\las\\presentaciones")
        if pathlib.Path.home().name in texto:
            raise RuntimeError(f"{f} trae una ruta de la computadora")
        destino.write_text(texto, encoding="utf-8")
    if g.NUBE.exists():
        (LOCAL / "estado.json").write_text(g.compacto(json.loads(g.NUBE.read_text(encoding="utf-8"))), encoding="utf-8")
    sube("Actualiza agenda")
    print("publicado")


if __name__ == "__main__":
    sys.exit(main())

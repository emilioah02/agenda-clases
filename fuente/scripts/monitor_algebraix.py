"""Revisa Algebraix en SOLO LECTURA y guarda un resumen sin nombres ni notas de alumnos.

Lee: mensajes sin leer, actividades vencidas sin calificar, actividades por vencer y asistencias pendientes.
Nunca envía nada a Algebraix: el único POST es el de entrada (login).
Salida: data/monitor/estado.json (data/ no se sube a GitHub).
Uso:  python scripts/monitor_algebraix.py
"""
import datetime as dt
import html
import json
import pathlib
import re
import sys

import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
SALIDA = ROOT / "data" / "monitor" / "estado.json"
B = "https://c1-eurotexcoco.algebraix.com"
INICIO_T2 = dt.date(2026, 11, 17)
INICIO_EMILIO = dt.date(2026, 11, 30)  # las listas de antes son del docente anterior
CLASES = {"3WVPCTWU": "Matemáticas Newton", "JYDU7SBA": "Matemáticas Tesla", "KELQLVV0": "Thinking Lab Johnson",
          "X91Z8G71": "Thinking Lab Newton", "FPIX8QZJ": "Thinking Lab Pascal", "RKXFAUDK": "Thinking Lab Tesla"}


class Cambio(Exception):
    """Algebraix no respondió como se esperaba: mejor avisar que decir «todo en orden»."""


def entrar():
    texto = (ROOT / "ACCESOS.local.md").read_text(encoding="utf-8").split("## Algebraix")[1].split("\n## ")[0]
    usuario = re.search(r"Usuario:\s*`([^`]+)`", texto)[1]
    clave = re.search(r"Contraseña:\s*`([^`]+)`", texto)[1]
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140 Safari/537.36"
    s.get(B + "/bin/g/start/default/?x_load=0", timeout=40)
    r = s.post(B + "/bin/g/start/login_do/", data={"username": usuario, "password": clave}, timeout=40)
    if "/bin/t/start" not in r.url:
        raise Cambio("no dejó entrar (¿cambió la contraseña o pide código?)")
    return s


def leer(s, ruta, debe_tener):
    r = s.get(B + ruta, timeout=40)
    r.encoding = "iso-8859-1"
    if r.status_code != 200 or debe_tener not in r.text:
        raise Cambio(f"la pantalla {ruta.split('?')[0]} no abrió como siempre")
    return r.text


def meses(a, b):
    y, m = a.year, a.month
    while (y, m) <= (b.year, b.month):
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def revisar(ahora=None):
    ahora = ahora or dt.datetime.now()
    hoy = ahora.date()
    s = entrar()

    inicio = leer(s, "/bin/t/start/default/", "Pendientes")
    m = re.search(r'icon__pill[^>]*>\s*(\d+)\s*</span>(?:(?!</li>).)*?Mensajes sin leer', inicio, re.S)
    mensajes = int(m[1]) if m else 0

    eventos = {}
    for y, mes in meses(INICIO_T2, hoy + dt.timedelta(days=14)):
        c = leer(s, f"/bin/t/calendar/default/?month={mes}&year={y}", "var source")
        for e in re.finditer(r"end: '([\d-]+)',\s*title: [^`]*`([^`]*)`.*?url: \"([^\"]*)\"", c, re.S):
            a = re.search(r"action_id=(\w+)", e[3])
            if a:
                eventos[a[1]] = (dt.date.fromisoformat(e[1]), html.unescape(e[2]).strip())

    por_calificar, proximas, calificadas = [], [], 0
    for ident, (fin, titulo) in sorted(eventos.items(), key=lambda x: x[1]):
        if not INICIO_T2 <= fin <= hoy + dt.timedelta(days=7):
            continue
        r = s.get(f"{B}/bin/t/homework/grades/?action_id={ident}", timeout=40)
        r.encoding = "iso-8859-1"
        campos = re.findall(r'<input[^>]*name="G_(\w{8})_\w+"[^>]*>', r.text)
        if not campos:  # evento del colegio o actividad sin criterio: no lleva calificación
            continue
        llenos = len(re.findall(r'<input[^>]*name="G_\w{8}_\w+"[^>]*?\bvalue="[^"]+"', r.text))
        item = dict(id=ident, titulo=titulo, clase=CLASES.get(campos[0], "otra clase"), vence=fin.isoformat(),
                    faltan=len(campos) - llenos, total=len(campos), url=f"{B}/bin/t/homework/grades/?action_id={ident}")
        if fin > hoy:
            proximas.append(item)
        elif item["faltan"]:
            por_calificar.append(item)
        else:
            calificadas += 1

    listas = []
    for k in range(30, -1, -1):
        d = hoy - dt.timedelta(days=k)
        if d.weekday() > 4 or d < INICIO_EMILIO or (k == 0 and ahora.hour < 13):  # lo de hoy solo cuenta ya pasadas las clases
            continue
        a = leer(s, "/bin/t/attendance/default/?date=" + d.strftime("%d%%2F%m%%2F%Y"), "attendance")
        faltan = []
        for li in re.findall(r"<a [^>]*attendance/class/.*?</a>", a, re.S):
            c = re.search(r"[?&;]id=(\w{8})", li)
            if c and c[1] in CLASES and re.search(r'title="Pendiente', li):
                faltan.append(CLASES[c[1]])
        if faltan:
            listas.append(dict(fecha=d.isoformat(), clases=faltan, url=f"{B}/bin/t/attendance/default/?date={d.strftime('%d%%2F%m%%2F%Y')}"))

    return dict(ok=True, revisado=ahora.isoformat(timespec="minutes"), mensajes=mensajes, porCalificar=por_calificar,
                proximas=proximas, calificadas=calificadas, listas=listas)


def main():
    try:
        estado = revisar()
    except (Cambio, requests.RequestException) as e:
        motivo = str(e) if isinstance(e, Cambio) else "no hubo conexión con Algebraix"
        estado = dict(ok=False, revisado=dt.datetime.now().isoformat(timespec="minutes"), error=motivo)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps(estado, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(estado, ensure_ascii=False, indent=1))
    return 0 if estado["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

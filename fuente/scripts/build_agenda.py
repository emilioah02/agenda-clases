"""Genera agenda/index.html: qué hacer en cada clase, día por día, con lista de verificación.

Sale del mismo calendario que la planeación (scripts/plan_ciclo.py).
Uso:  python scripts/build_agenda.py
"""
import datetime as dt
import json
import pathlib

from plan_ciclo import DIAS, FIN_T2, MAT, MESES, REGRESO_ENERO, SEMANAS_T2, SEMANAS_T3, SIN_CLASE, UNIDADES, CALC, clases, sesiones

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = dt.date
AX = "https://c1-eurotexcoco.algebraix.com"
LISTA = AX + "/bin/t/attendance/default/"
CLASE = AX + "/bin/t/classes/view_instance/?id="
ID_MAT = {"Newton": "3WVPCTWU", "Tesla": "JYDU7SBA"}
UNOI = "https://lms.unoi.com.mx"
ID_TL = {"Johnson": "KELQLVV0", "Newton": "X91Z8G71", "Pascal": "FPIX8QZJ", "Tesla": "RKXFAUDK"}

# día de la semana -> (inicio, fin) de Matemáticas por grupo
HORA_MAT = {"Tesla": {0: ("9:50", "11:30"), 1: ("10:40", "12:20"), 3: ("7:00", "8:40")},
            "Newton": {1: ("7:00", "8:40"), 2: ("7:00", "8:40"), 4: ("7:00", "8:40")}}
# Thinking Lab: (día, grupo, inicio, fin)
HORA_TL = [(1, "Johnson", "8:40", "9:30"), (2, "Tesla", "10:40", "11:30"), (3, "Pascal", "8:40", "9:30"),
           (3, "Newton", "10:40", "11:30")]
DIA_LARGO = ["lunes", "martes", "miércoles", "jueves", "viernes"]
ULTIMO_DIA = {"Newton": D(2026, 12, 15), "Tesla": D(2026, 12, 17)}  # última clase de cada grupo antes de vacaciones
HM = "08_HABILIDAD_MATEMATICA\\"
ROTA_TL = ["HABILIDAD MATEMATICA 1.ppt", "PROBLEMAS 1.ppt", "psicometricos 1.ppt", "series 1.ppt", "HABILIDAD MATEMATICA 3.ppt",
           "GAUSS 1.ppt", "PSICOMETRICOS 2.ppt", "series 2.ppt", "HABILIDAD MATEMATICA 4.ppt", "SUMATORIAS.pptx",
           "PSICOMETRICOS  3.pptx", "series 3.ppt", "concepto definicion.ppt", "series armonicas.ppt"]

AVISOS = {
    D(2026, 12, 3): ["Entregar a coordinación la planeación del 30 nov al 18 dic (su fecha era el 27 de noviembre)."],
    D(2026, 12, 8): ["Esta semana se termina el Big Challenge y empieza la Esfera 1.",
                     "9:50: reunión con coordinación para ponerte en contexto (semáforo y recuperación).",
                     "Esta semana: mandar al grupo de WhatsApp la lista de alumnos en foco rojo y empezar la hora de recuperación."],
    D(2026, 12, 11): ["Fecha de corte del 1er semáforo del 2do trimestre (periodo 17 nov – 11 dic).",
                      "Reunión con padres y entrega de reportes: Newton 10:15, Tesla 11:00."],
    D(2026, 12, 14): ["El semáforo vence hoy a las 23:59. Ya quedó capturado en Algebraix el 14 de diciembre."],
    D(2026, 12, 15): ["Visita de los Reyes Magos y piñatas; horario normal de clases.",
                      "Piñata de Tesla: ronda 3, de 11:10 a 11:40, dentro de tu clase de Matemáticas. Tú los llevas, inicias la convivencia "
                      "y también la cierras. Quedan unos 70 minutos de clase: 10:40–11:10 y 11:40–12:20.",
                      "Mañana miércoles 16 NO hay clases (salida académica). Es la única clase de Newton esta semana."],
    D(2026, 12, 17): ["Último día de clases. Mañana viernes 18 no hay clases: comida de fin de año. Regreso: jueves 7 de enero.",
                      "Hoy se entrega la planeación del 7 de enero al 5 de marzo.",
                      "El pago de las clases de hoy llega en la primera quincena de enero.",
                      "Puede haber reunión o capacitación entre el 4 y el 6 de enero: esperar confirmación."],
    D(2027, 1, 8): ["Revisar en UNOi las Keys del Big Challenge de quien no las había hecho al 15-dic (11 en Tesla, 13 en Newton) y capturar en Algebraix: promedio de UNOi o 0 si siguen sin hacerlas (python3 / node scripts/ax).",
                    "Capturar «A2. Esfera 1» cuando cada grupo termine la página 63."],
    D(2027, 2, 9): ["Pedir a coordinación la fecha exacta del examen (periodo del 17 al 24 de febrero)."],
    D(2027, 2, 16): ["Mañana inician los exámenes trimestrales (17 al 24 de febrero)."],
    D(2027, 3, 4): ["Mañana termina el 2do trimestre: todas las calificaciones deben estar en Algebraix."],
}


def nom(p):
    return p.split("\\")[-1]


def lista():
    return ["En clase", "Pasar lista en Algebraix", LISTA]


def clase_unidad(c, i, n, grupo, tentativo):
    """c = clase de plan_ciclo.clases(); i = número de sesión (1..n) del grupo en la semana."""
    if c["hecho"]:
        return dict(titulo="Arranque del trimestre", tema="presentación, habilidad matemática y primeras páginas del libro",
                    ppts=[HM + "HABILIDAD MATEMATICA 1.ppt"], bloques=[("0–100", c["hecho"])],
                    checks=[lista(), ["En clase", "Lo que se hizo: " + c["hecho"], None]], tent=tentativo)
    u = UNIDADES[c["u"]]
    p = u["ppts"]
    p1, p2, p3 = p[0], p[1 if len(p) > 1 else 0], p[-1]
    corto, rol = u["corto"], c["rol"]
    pg = c["pags"]
    pags = "" if not pg else (f", páginas {pg.replace('-', ' a ')}" if pg[0].isdigit() else f", {pg}")
    libro = f"{c['sec']}{pags}"
    if rol == 1:
        ppts = [p1]
        bloques = [("0–10", "Pasas lista."),
                   ("10–40", f"Proyectas «{nom(p1)}» y explicas {u['tema']}." + (f" Ejemplo: {u['ejemplo']}" if u.get("ejemplo") else "")),
                   ("40–90", f"Libro: {libro}. Lo resuelven entre todos; pasas por las bancas revisando."),
                   ("90–100", "Revisan respuestas y sellas a quien terminó. Avisas las Keys.")]
    elif rol == 2:
        ppts = [p2]
        bloques = [("0–10", "Pasas lista."),
                   ("10–40", f"Proyectas «{nom(p2)}». Practican en el cuaderno" + (f": {u['practica']}." if u.get("practica") else ".")),
                   ("40–90", f"Libro: {libro}. Revisas en las bancas."),
                   ("90–100", "Revisan respuestas; corrigen con otro color.")]
    else:
        ppts = [p3]
        bloques = [("0–10", "Pasas lista."),
                   ("10–25", f"Repaso: 3 ejercicios en el pizarrón con apoyo de «{nom(p3)}»."),
                   ("25–80", f"Libro: {libro}." + (f" Reto: {u['reto']}." if u.get("reto") else "")
                    + (f" Quien termina hace el imprimible {u['imprimible']}." if u.get("imprimible") else "")),
                   ("80–100", f"Sellas todas las páginas de «{u['nombre']}» y anotas quién no terminó.")]
    checks = [["Antes", "Tener abierta la presentación: " + " y ".join(nom(x) for x in ppts), None],
              ["Antes", "Tener abierto en UNOi el libro con respuestas (Diario de Aprendizaje. Con respuestas)", UNOI], lista(),
              ["En clase", "Explicar con las diapositivas", None],
              ["En clase", f"Resolver el libro: {libro}", None], ["En clase", "Revisar y sellar el libro", None]]
    keys = u.get("keys") or []
    if rol == 1:
        checks.append(["En clase", "Avisar las Keys en UNOi" + (": " + "; ".join(keys) if keys else ""), None])
    checks.append(["Después", "Anotar quién faltó con el libro o no trabajó", None])
    if rol == 3:
        checks.append(["Después", f"Calificar «{corto}» en Algebraix (Actividad en Clase)", CLASE + ID_MAT[grupo]])
        checks.append(["Después", f"Revisar en UNOi quién hizo las Keys y calificar «KEYS {corto.upper()}» (Plataforma)", CLASE + ID_MAT[grupo]])
    return dict(titulo=u["nombre"], tema=u["tema"], ppts=ppts, bloques=bloques, checks=checks, tent=tentativo)


def clase_especial(tipo, i, n, grupo):
    g = CLASE + ID_MAT[grupo]
    if tipo == "reactivacion":
        return dict(titulo="Reactivación", tema="repaso de lo visto en diciembre", ppts=[CALC],
                    bloques=[("0–20", "Pasas lista. Cálculo mental con «Calculo Mental Supervision.pptx» (10 reactivos)."),
                             ("20–80", "Rally por equipos de 4: 9 ejercicios, 3 de gráficas, 3 de áreas con álgebra y 3 de variación lineal e inversa."),
                             ("80–100", "Revisan en el pizarrón los que más fallaron.")],
                    checks=[lista(), ["En clase", "Rally de repaso por equipos", None],
                            ["Después", "Anotar qué tema salió más bajo", None]])
    if tipo == "guia":
        b = [[("0–15", "Pasas lista. Entregas la guía de estudio impresa."),
              ("15–85", "Guía, bloque 1: gráficas, áreas con álgebra, variación lineal e inversa y raíz cuadrada. Un alumno por reactivo al pizarrón."),
              ("85–100", "Corrigen la guía con otro color.")],
             [("0–10", "Pasas lista."),
              ("10–85", "Guía, bloque 2: sucesiones cuadráticas, sistemas 2 × 2 y ángulos en la circunferencia."),
              ("85–100", "Firmas la guía de revisada.")],
             [("0–10", "Pasas lista. Indicaciones del examen."),
              ("10–90", "Simulacro de 15 reactivos en 50 minutos y calificación entre pares. Si coordinación puso el examen hoy, se aplica el examen."),
              ("90–100", "Cada alumno anota qué reactivos debe repasar.")]][min(i, 3) - 1]
        ch = [lista(), ["En clase", "Trabajar la guía de estudio", None], ["En clase", "Revisar y firmar la guía", None]]
        if i == n:
            ch.append(["Después", "Registrar y calificar «Guía» en Algebraix (criterio Guía)", g])
        return dict(titulo="Guía y repaso", tema="repaso para el examen trimestral", ppts=[], bloques=b, checks=ch)
    if tipo == "examen":
        b = [[("0–10", "Pasas lista. Acomodas al grupo y das indicaciones."), ("10–95", "Aplicas el examen trimestral."),
              ("95–100", "Recoges los exámenes.")],
             [("0–15", "Pasas lista. Entregas exámenes calificados."),
              ("15–85", "Revisan el examen reactivo por reactivo; corrigen en el cuaderno."),
              ("85–100", "Firman de enterados su calificación.")],
             [("0–15", "Pasas lista. Cada alumno revisa su calificación por criterio."),
              ("15–85", "En parejas resuelven los 5 reactivos con más errores del grupo."),
              ("85–100", "Reciben pendientes.")]][min(i, 3) - 1]
        ch = [lista()]
        ch += [["En clase", "Aplicar el examen", None], ["Después", "Pasarle los exámenes a Claude para calificar", None]] if i == 1 else \
              [["En clase", "Entregar y revisar exámenes", None]]
        if i == 2:
            ch.append(["Después", "Registrar «Examen» en Algebraix (criterio Examen)", g])
        return dict(titulo="Examen trimestral", tema="evaluación del 2do trimestre", ppts=[], bloques=b, checks=ch)
    # cierre
    u = UNIDADES["BC3"]
    if i == 1:
        b = [("0–15", "Pasas lista. Cada alumno revisa su calificación final del trimestre."),
             ("15–85", "Entregan pendientes y corrigen lo que falte en el libro."), ("85–100", "Aclaras dudas de calificaciones.")]
        ch = [lista(), ["En clase", "Revisar calificaciones con cada alumno", None],
              ["Después", "Confirmar que todo el 2do trimestre está capturado en Algebraix", g]]
        return dict(titulo="Cierre del trimestre", tema="calificaciones y pendientes", ppts=[], bloques=b, checks=ch)
    b = [("0–10", "Pasas lista."), ("10–45", f"Proyectas «{nom(u['ppts'][0])}» y explicas {u['tema']}."),
         ("45–90", "Libro: páginas del Big Challenge del 3er trimestre."), ("90–100", "Revisan y sellas.")]
    ch = [["Antes", "Tener abierta la presentación: " + nom(u["ppts"][0]), None], lista(),
          ["En clase", "Explicar con las diapositivas", None], ["En clase", "Resolver y sellar el libro", None]]
    return dict(titulo="Inicio del Big Challenge T3", tema=u["tema"], ppts=[u["ppts"][0]], bloques=b, checks=ch)


def clase_tl(k, grupo):
    if grupo in DIAS:  # Newton y Tesla ya vieron «HABILIDAD MATEMATICA 1.ppt» en Matemáticas
        k += 1
    p = ROTA_TL[k % len(ROTA_TL)]
    ppts = [HM + p] + ([HM + "CUADROS MAGICOS.ppt"] if k == 0 else [])
    primera = k == 0
    entrada = "Reto de entrada: cuadro mágico de 3 × 3 («CUADROS MAGICOS.ppt», diapositiva 2)." if primera else \
        "Reto de entrada: 5 reactivos de cálculo mental («Calculo Mental Supervision.pptx»)."
    if not primera:
        ppts.append(CALC)
    return dict(titulo="Thinking Lab", tema="razonamiento y problemas de ingenio", ppts=ppts,
                bloques=[("0–5", "Pasas lista."), ("5–15", entrada),
                         ("15–40", f"En equipos de 3 resuelven 5 problemas de «{p}». Un punto por problema resuelto y explicado."),
                         ("40–50", "Cada equipo explica un problema al grupo.")],
                checks=[["Antes", f"Tener abierta la presentación: {p}", None], lista(),
                        ["En clase", "Reto de entrada", None], ["En clase", "Problemas por equipos", None],
                        ["En clase", "Un equipo explica cada problema", None]])


def dia_txt(d):
    return f"{DIA_LARGO[d.weekday()]} {d.day} de {MESES[d.month]}"


def guion(lista):
    """Agrega «decir» (frases para el grupo) y la tarea. lista = [(fecha, clase del plan o None, tarjeta)] de un grupo, en orden.

    La tarea empieza al regreso de vacaciones: se deja en la primera clase de la unidad y se revisa en la que la cierra.
    Los checks nuevos van SIEMPRE al final: las palomitas guardadas se reconocen por su posición.
    """
    dejada = {}  # unidad -> fecha de entrega
    for k, (d, plan, t) in enumerate(lista):
        inicio, cierre = [], []
        sig = lista[k + 1][0] if k + 1 < len(lista) else None
        rol = plan["rol"] if plan and not plan["hecho"] else 0
        if rol:
            clave, u = plan["u"], UNIDADES[plan["u"]]
            keys = "; ".join(u.get("keys") or [])
            inicio.append(f"Saquen el libro y el cuaderno. Hoy vemos {u['tema']}.")
            if d >= REGRESO_ENERO and clave not in dejada and u.get("tarea"):
                entrega = next((x for x, q, _ in lista[k + 1:] if q and q["u"] == clave and q["rol"] == 3), sig)
                if entrega:
                    dejada[clave] = entrega
                    t["tarea"] = dict(texto=u["tarea"], entrega=entrega.isoformat(), apoyo=[nom(x) for x in t["ppts"]])
                    cierre.append(f"Chavos, apunten la tarea en el cuaderno: {u['tarea'][0].lower() + u['tarea'][1:]} Se entrega el {dia_txt(entrega)}. "
                                  "Está basada en lo que vimos hoy en las diapositivas.")
                    t["checks"].append(["En clase", f"Dejar la tarea y que la apunten (entrega: {dia_txt(entrega)})", None])
            elif dejada.get(clave) == d:
                inicio.append("Chavos, saquen la tarea. Paso a sus lugares a revisarla y sellarla.")
                t["checks"].append(["En clase", "Revisar y sellar la tarea; anotar quién no la trajo", None])
            elif dejada.get(clave) and dejada[clave] > d:
                cierre.append(f"No olviden la tarea: se entrega el {dia_txt(dejada[clave])}. ¿Alguien tiene dudas?")
                t["checks"].append(["En clase", "Recordar la tarea", None])
            if keys and rol < 3:
                cierre.append(f"Chavos, entren a UNOi y hagan las Keys: {keys}. Cuentan para el criterio de Plataforma.")
            elif keys:
                cierre.append(f"Último aviso: quien no haya hecho las Keys en UNOi, que las termine hoy en casa: {keys}. Las voy a calificar.")
            if rol == 3:
                cierre.append("Al que le falten páginas del libro, me las trae completas la próxima clase.")
        elif t["titulo"] == "Guía y repaso":
            inicio.append("Saquen la guía. Todo lo que viene aquí puede venir en el examen; pregunten lo que no entiendan.")
            cierre.append("Chavos, de tarea terminen en casa los reactivos de la guía que vimos hoy y corrijan los que fallaron.")
        elif t["titulo"] == "Examen trimestral" and "Aplicas" in t["bloques"][1][1]:
            inicio.append("Guarden todo. Solo lápiz, goma y pluma sobre la banca. Lean cada reactivo completo antes de contestar.")
        elif t["titulo"] == "Cierre del trimestre":
            cierre.append("Chavos, última oportunidad para entregar pendientes: después de esta semana ya no puedo mover calificaciones.")
        if d == ULTIMO_DIA.get(t["grupo"]):
            cierre.append("Descansen mucho. Regresamos el jueves 7 de enero. Antes de regresar, terminen las Keys que deban en UNOi.")
        elif sig and rol:
            cierre.append(f"Nos vemos el {dia_txt(sig)}. Traigan el libro.")
        t["decir"] = dict(inicio=inicio, cierre=cierre)


def main():
    dias = {}
    por_grupo = {g: [] for g in DIAS}

    def agrega(d, c):
        dias.setdefault(d, []).append(c)

    semanas = [(l, c, t, False) for l, c, t in SEMANAS_T2] + [(l, c, t, True) for l, c, t in SEMANAS_T3]
    for k, (lunes, clave, tipo, tent) in enumerate(semanas):
        desde = REGRESO_ENERO if lunes < REGRESO_ENERO <= lunes + dt.timedelta(days=4) else None
        for grupo in DIAS:
            ds = sesiones(lunes, grupo, desde)
            cs = clases(lunes, clave, tipo, len(ds), grupo) if clave else []
            for i, d in enumerate(ds, 1):
                if cs:
                    c = clase_unidad(cs[i - 1], i, len(ds), grupo, tent)
                elif tent:
                    c = clase_especial(tipo, i, len(ds), grupo)
                    c["tent"] = True
                else:
                    c = clase_especial(tipo, i, len(ds), grupo)
                ini, fin = HORA_MAT[grupo][d.weekday()]
                c.update(ini=ini, fin=fin, mat=True, grupo=grupo, sesion=f"Sesión {i} de {len(ds)}")
                por_grupo[grupo].append((d, cs[i - 1] if cs else None, c))
                agrega(d, c)
        for wd, grupo, ini, fin in HORA_TL:
            d = lunes + dt.timedelta(days=wd)
            if d in SIN_CLASE or (desde and d < desde):
                continue
            c = clase_tl(k, grupo)
            c.update(ini=ini, fin=fin, mat=False, grupo=grupo, sesion="50 min", tent=tent)
            c["decir"] = dict(inicio=["Hagan equipos de 3. Cada problema vale un punto solo si lo saben explicar."],
                              cierre=["Chavos, entren a Progrentis esta semana y avancen su unidad: es la calificación de Thinking Lab."])
            agrega(d, c)

    for lista_grupo in por_grupo.values():
        guion(lista_grupo)

    def minutos(c):
        h, m = c["ini"].split(":")
        return int(h) * 60 + int(m)

    salida = []
    for d in sorted(dias):
        salida.append(dict(f=d.isoformat(), avisos=AVISOS.get(d, []), clases=sorted(dias[d], key=minutos)))
    festivos = [dict(f=d.isoformat(), t=t) for d, t in sorted(SIN_CLASE.items())]
    data = dict(generado=dt.date.today().isoformat(), base=MAT, fin_t2=FIN_T2.isoformat(), dias=salida, festivos=festivos)
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (ROOT / "agenda" / "plantilla.html").read_text(encoding="utf-8").replace("__DATOS__", js)
    (ROOT / "agenda" / "index.html").write_text(html, encoding="utf-8")
    print(f"agenda/index.html: {len(salida)} días, {sum(len(x['clases']) for x in salida)} clases")


if __name__ == "__main__":
    main()

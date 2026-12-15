"""Calendario y contenidos de Matemáticas II (2° sec., Newton y Tesla) para lo que resta del ciclo 26-27.

Fuente de contenidos: formatos/DOSIFICACION MATE 2.pdf (UNOi). Fechas del 2do trimestre: avisos del colegio
(17 nov – 5 mar; exámenes 17–24 feb; vacaciones de invierno hasta el 6 de enero).
Las fechas del 3er trimestre son TENTATIVAS: el colegio aún no las ha dado.

Revisado contra la plataforma UNOi el 2-dic-2026 (títulos de las Esferas, secciones, Keys y páginas del diario
de aprendizaje, tomadas de las guías docentes). Cada Esfera tiene las lecciones Analizo, Reconozco, Investigo
(ahí están las Keys), Comprendo, Practico y Aplico.

Avance real (dicho por Emilio el 2-dic): del 30-nov al 2-dic cada grupo tuvo dos clases; hicieron portada,
«HABILIDAD MATEMATICA 1.ppt» en el cuaderno y las primeras 4 páginas del libro del 2do trimestre (2 por día).
Por eso el Big Challenge se termina la semana del 7-dic y todo lo demás se acomoda en MIXTAS.

Aviso del colegio (7-dic): miércoles 16-dic sin clases (salida académica), jueves 17-dic último día de clases,
viernes 18-dic comida de fin de año. Newton pierde dos de sus tres sesiones de esa semana y Tesla ninguna, así que
Newton va una sesión atrás hasta la semana del 11-ene (MIXTAS_GRUPO).

Avance real (dicho por Emilio el 15-dic): Newton y Tesla van en la página 61 del diario (Esfera 1, actividades 04–06) y ya
resolvieron en el cuaderno «PERIMETROS ALGEBRAICOS.ppt», además de «ESTADISTICA, Tablas.ppt» y «MONOMIOS.ppt».
Tesla cierra la Esfera 1 hoy martes 15 con «Sube nivel» (página 62); Newton la cierra al regresar (viernes 8-ene).
"""
import datetime as dt

D = dt.date
MAT = r"C:\ruta\de\las\presentaciones"
DIAS = {"Tesla": (0, 1, 3), "Newton": (1, 2, 4)}  # lun=0 … vie=4 (bloques de 100 min)
SIN_CLASE = {D(2026, 12, 16): "Salida académica: sin clases", D(2026, 12, 18): "Comida de fin de año: sin clases",
             D(2027, 2, 1): "Día de la Constitución", D(2027, 3, 15): "Natalicio de Benito Juárez",
             D(2027, 5, 5): "Batalla de Puebla"}
MESES = ["", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
         "noviembre", "diciembre"]
DSEM = ["lun", "mar", "mié", "jue", "vie"]


def sesiones(lunes, grupo, desde=None, hasta=None):
    out = []
    for wd in DIAS[grupo]:
        d = lunes + dt.timedelta(days=wd)
        if d in SIN_CLASE or (desde and d < desde) or (hasta and d > hasta):
            continue
        out.append(d)
    return out


def fecha(d):
    return f"{DSEM[d.weekday()]} {d.day} {MESES[d.month][:3]}"


def rango(a, b):
    if a.month == b.month:
        return f"{a.day}-{b.day} de {MESES[a.month].capitalize()}"
    return f"{a.day} de {MESES[a.month].capitalize()}-{b.day:02d} de {MESES[b.month].capitalize()}"


CALC = "01_ARITMETICA\\Calculo Mental Supervision.pptx"

UNIDADES = {
    "BC2": dict(
        nombre="Big Challenge. La cita", corto="Big Challenge T2", tema="histogramas, polígonos de frecuencias y gráficas de línea",
        pags=["32-37", "38-43", "44-47"],
        contexto="Los alumnos reciben a diario información en gráficas (redes, noticias, deportes) y necesitan leerla y "
                 "construirla con criterio para sostener una opinión con datos.",
        contenido=["Obtención y representación de información", "Recolecta, registra y lee datos en histogramas.",
                   "Recolecta, registra y lee datos en polígonos de frecuencias.",
                   "Recolecta, registra y lee datos en gráficas de línea."],
        pda="Recolecta, registra, lee y comunica información mediante histogramas, gráficas poligonales y de línea.",
        proposito="organizar datos en una tabla de frecuencias con intervalos y representarlos en un histograma, un polígono "
                  "de frecuencias y una gráfica de línea, interpretando lo que muestran.",
        keys=["Histogramas", "Polígonos de frecuencias", "Gráficas de líneas"], imprimible="Maths Mastery T2_1",
        ppts=["06_PROBABILIDAD_Y_ESTADISTICA\\ESTADISTICA, Tablas.ppt"],
        detonadoras="¿Cómo sabes si una gráfica te está diciendo la verdad?, ¿qué estatura es la más común en el salón? y "
                    "¿cómo cambió la temperatura de hoy hora por hora?",
        ejemplo="Con las estaturas del grupo se arma en el pizarrón la tabla de frecuencias con intervalos de 5 cm y su histograma.",
        practica="tablas de frecuencia con intervalos, histograma y polígono de frecuencias de un mismo conjunto de datos",
        reto="gráfica de línea de una variable que cambia en el tiempo (temperatura, pasos, minutos de pantalla) y lectura de tendencias",
        tarea="Encuesta a 20 personas (estatura o tiempo de traslado), tabla de frecuencias con intervalos, histograma y polígono de frecuencias en el cuaderno.",
        dificultad="Suelen confundir histograma con gráfica de barras y la marca de clase con el límite del intervalo; se trabajará un ejemplo completo en conjunto."),
    "E1": dict(
        nombre="Esfera 1. Repartir lo desconocido", corto="Esfera 1", pags=["51-53", "54-58", "59-63"], tema="áreas de figuras y expresiones cuadráticas",
        contexto="Para calcular terrenos, pisos o pantallas cuyas medidas no se conocen del todo hace falta expresar el área con letras.",
        contenido=["Introducción al álgebra", "Plantea expresiones algebraicas que determinan el área de figuras geométricas.",
                   "Identifica la diferencia entre las expresiones lineales y cuadráticas que determinan el área de una figura geométrica.",
                   "Resuelve problemas que implican la agrupación de términos semejantes para obtener el área de figuras geométricas."],
        pda="Representa algebraicamente áreas que generan una expresión cuadrática.",
        proposito="plantear la expresión algebraica del área de una figura, distinguir si es lineal o cuadrática y reducir términos semejantes.",
        keys=["Diferencias entre ecuación lineal y cuadrática en áreas", "Área de figuras que representan expresiones cuadráticas"], imprimible="Maths Mastery T2_2",
        ppts=["02_ALGEBRA\\MONOMIOS.ppt", "02_ALGEBRA\\PROPIEDAD DISTRIBUTIVA.ppt", "02_ALGEBRA\\Simplificacion Algebraica.ppt",
              "02_ALGEBRA\\PERIMETROS ALGEBRAICOS.ppt"],
        detonadoras="¿Cómo calculo el área de un terreno si solo sé que el largo mide 3 metros más que el ancho?, ¿por qué x·x no es 2x? y "
                    "¿qué cambia en el área si duplico un lado?",
        ejemplo="Rectángulo de lados x y x + 3: se obtiene x² + 3x con propiedad distributiva y se compara con su perímetro 4x + 6 (lineal).",
        practica="multiplicación de monomio por monomio y por binomio, y reducción de términos semejantes en áreas de rectángulos y cuadrados",
        reto="áreas de figuras compuestas por varios rectángulos con lados algebraicos",
        tarea="10 ejercicios: escribir y simplificar la expresión del área de rectángulos y figuras compuestas con lados algebraicos.",
        dificultad="Confunden x + x con x·x y suman términos que no son semejantes; se usarán modelos de área (mosaicos) antes de la regla."),
    "E2": dict(
        nombre="Esfera 2. El Universo y sus fuerzas", corto="Esfera 2", pags=["64-67", "68-72", "73-77"], tema="variación lineal y proporcionalidad inversa",
        contexto="Muchos fenómenos (costo por kilómetro, velocidad y tiempo de un viaje) se describen con variación lineal o inversa.",
        contenido=["Funciones", "Resuelve problemas de variación lineal con el uso de gráficas, tablas y ecuaciones, incluyendo fenómenos de la física y otros contextos.",
                   "Resuelve problemas de proporcionalidad inversa con el uso de gráficas, tablas y ecuaciones, incluyendo fenómenos de la física y otros contextos."],
        pda="Relaciona e interpreta la proporcionalidad inversa de dos magnitudes o cantidades y usa una tabla, gráfica o representación algebraica en diversos contextos.",
        proposito="distinguir una situación de variación lineal de una de proporcionalidad inversa y resolverla con tabla, gráfica y ecuación.",
        keys=["Situaciones de proporcionalidad inversa (tablas y gráficas)", "Aplicación de la proporcionalidad inversa"], imprimible="Maths Mastery T2_3",
        ppts=["02_ALGEBRA\\VARIACION LINEAL.ppt", "02_ALGEBRA\\VARIACION GRAFICOS INVERSA Y LINEAL.ppt", "01_ARITMETICA\\REGLAS DE TRES INVERSA.ppt"],
        detonadoras="Si voy al doble de velocidad, ¿llego en la mitad del tiempo?, ¿cuánto cuesta un viaje en taxi de 7 km? y ¿cómo se ve en una gráfica algo que crece siempre igual?",
        ejemplo="Taxi con banderazo: y = 9x + 15 (tabla, gráfica recta). Viaje de 240 km: t = 240 / v (tabla, gráfica curva).",
        practica="tablas, gráficas y ecuaciones y = mx + b; identificación de la constante k en y = k / x",
        reto="problemas de física: velocidad–tiempo, presión–volumen y llenado de tanques",
        tarea="10 problemas: 5 de variación lineal y 5 de proporcionalidad inversa, cada uno con tabla y ecuación.",
        dificultad="Tratan toda relación como directa; se pedirá verificar siempre con la tabla si el cociente o el producto es constante."),
    "E3": dict(
        nombre="Esfera 3. Directo a la raíz", corto="Esfera 3", pags=["80-81", "82-86", "87-91"], tema="raíz cuadrada y aproximación de raíces",
        contexto="Para saber el lado de un terreno cuadrado a partir de su área, o estimar distancias, se necesita la raíz cuadrada.",
        contenido=["Extensión del significado de las operaciones y sus relaciones inversas",
                   "Identifica el cuadrado perfecto de un número entero utilizando representaciones numéricas y geométricas.",
                   "Determina la raíz cuadrada de un número.", "Aproxima la raíz de un entero que no es cuadrado perfecto."],
        pda="Calcula potencias con exponente entero y la raíz cuadrada. Usa la notación científica.",
        proposito="reconocer cuadrados perfectos, calcular raíces cuadradas exactas y aproximar las que no lo son.",
        keys=["Cuadrados y raíz cuadrada", "Aproximación de la raíz cuadrada"], imprimible="Maths Mastery T2_4",
        ppts=["01_ARITMETICA\\RAICES CUADRADAS ARITMETICO Y BABILONICO.ppt", "01_ARITMETICA\\RAICES CUADRADAS Y CUBICAS.ppt"],
        detonadoras="¿Cuánto mide el lado de un cuadrado de 50 m² de área?, ¿entre qué dos enteros está la raíz de 20? y ¿cómo sacaban raíces sin calculadora?",
        ejemplo="Cuadrados perfectos del 1 al 20 con mosaicos; √50 entre 7 y 8, se afina a 7.07 con el método babilónico.",
        practica="raíces exactas, ubicación de raíces entre dos enteros y aproximación a un decimal por ensayo y por el método babilónico",
        reto="problemas de área y lado, y raíces de fracciones y decimales",
        tarea="10 ejercicios: 5 raíces exactas y 5 aproximadas a un decimal con procedimiento.",
        dificultad="Dividen entre 2 en lugar de sacar raíz; se reforzará con la relación lado–área del cuadrado."),
    "E4": dict(
        nombre="Esfera 4. Creciendo al ritmo de los números", corto="Esfera 4", pags=["94-95", "97-100", "101-104"], tema="sucesiones con progresión cuadrática",
        contexto="Patrones de figuras que crecen (mosaicos, gradas, panales) no aumentan siempre lo mismo y se modelan con reglas cuadráticas.",
        contenido=["Regularidades y patrones", "Analiza la sucesión cuadrática de figuras y determina la expresión algebraica de la regla general.",
                   "Analiza la sucesión cuadrática numérica y determina la expresión algebraica de la regla general."],
        pda="Representa algebraicamente una sucesión con progresión cuadrática de figuras y números.",
        proposito="reconocer una sucesión cuadrática por sus segundas diferencias y obtener su regla general.",
        keys=["Sucesión cuadrática de figuras", "Sucesión cuadrática de números"], imprimible="Maths Mastery T2_5",
        ppts=["08_HABILIDAD_MATEMATICA\\series 1.ppt", "08_HABILIDAD_MATEMATICA\\series 2.ppt", "08_HABILIDAD_MATEMATICA\\series 3.ppt"],
        detonadoras="¿Cuántos mosaicos tendrá la figura 20?, ¿por qué 1, 4, 9, 16… no aumenta siempre lo mismo? y ¿cómo adivino el término 100 sin escribir los 99 anteriores?",
        ejemplo="Repaso de aritméticas (an + b) y paso a 2, 6, 12, 20…: primeras y segundas diferencias, regla n² + n.",
        practica="tabla de diferencias y obtención de an² + bn + c en sucesiones de figuras y numéricas",
        reto="sucesiones de figuras (números triangulares, cuadrados con marco) y cálculo de términos lejanos",
        tarea="10 sucesiones: decidir si son aritméticas o cuadráticas y escribir su regla general.",
        dificultad="Aplican la regla aritmética a todo; se exigirá la tabla de primeras y segundas diferencias antes de proponer la regla."),
    "E5": dict(
        nombre="Esfera 5. Ecuaciones por pares", corto="Esfera 5", pags=["107-109", "110-114", "115-118"], tema="sistemas de dos ecuaciones lineales con dos incógnitas (métodos)",
        contexto="Problemas con dos datos desconocidos (precios, edades, mezclas) se resuelven planteando dos ecuaciones a la vez.",
        contenido=["Ecuaciones lineales y cuadráticas", "Resuelve sistemas de dos ecuaciones con dos incógnitas por diferentes métodos."],
        pda="Modela y soluciona sistemas de dos ecuaciones lineales con dos incógnitas por algún método para dar respuesta a un problema.",
        proposito="resolver un sistema 2 × 2 por el método gráfico, igualación, sustitución y suma y resta.",
        keys=["Planteamiento de sistemas de dos ecuaciones con dos incógnitas", "Solución gráfica de sistemas 2 × 2", "Propiedades de la igualdad",
              "Solución algebraica de sistemas I (igualación, sustitución)", "Solución algebraica de sistemas II (suma y resta)"],
        imprimible="Maths Mastery T2_6",
        ppts=["02_ALGEBRA\\ecuaciones de primer grado.ppt", "02_ALGEBRA\\ECU SIMULTANEAS 2 METODO REDUCCION GRAFICO.ppt",
              "02_ALGEBRA\\ECU SIMULTANEAS 2 METODO ARITMETICO.ppt"],
        detonadoras="Dos tacos y un refresco cuestan $55; un taco y dos refrescos, $50: ¿cuánto cuesta cada cosa?, ¿puede haber dos respuestas? y ¿qué significa el punto donde se cruzan dos rectas?",
        ejemplo="x + y = 10, x − y = 2 resuelto por gráfica y por suma y resta; después 2x + y = 55, x + 2y = 50.",
        practica="un mismo sistema resuelto por dos métodos; elección del método más corto",
        reto="sistemas con coeficientes negativos y fraccionarios, y comprobación de la solución",
        tarea="10 sistemas 2 × 2: 4 por suma y resta, 3 por sustitución y 3 por igualación, con comprobación.",
        dificultad="Errores de signo al despejar y al restar ecuaciones; se pedirá comprobar cada solución en las dos ecuaciones. "
                   "La presentación «ecuaciones de primer grado.ppt» trae errores aritméticos en las diapositivas 4 a 6: corregirlas antes de proyectar."),
    "E6": dict(
        nombre="Esfera 6. El punto de intersección", corto="Esfera 6", pags=["120-123", "124-128", "129-132"], tema="problemas que se resuelven con sistemas 2 × 2",
        contexto="Situaciones de compras, boletos, edades y mezclas requieren traducir el enunciado a dos ecuaciones.",
        contenido=["Ecuaciones lineales y cuadráticas", "Resuelve problemas mediante un sistema de dos ecuaciones con dos incógnitas."],
        pda="Modela y soluciona sistemas de dos ecuaciones lineales con dos incógnitas por algún método para dar respuesta a un problema.",
        proposito="traducir un problema a un sistema 2 × 2, resolverlo con el método más conveniente e interpretar la solución.",
        keys=["Comparación de métodos de solución de sistemas 2 × 2", "Problemas que se modelan con sistemas 2 × 2"],
        imprimible="Maths Mastery T2_7 y T2_8",
        ppts=["02_ALGEBRA\\ecuaciones con dos VARIABLES.docx", "02_ALGEBRA\\ECU SIMULTANEAS 2 METODO ARITMETICO.ppt",
              "10_LIBRO_PIERRE_FERMAT\\Libro 2 Math y relevos\\Math-Ecuaciones Simultaneas.doc"],
        detonadoras="En un corral hay gallinas y conejos: 20 cabezas y 56 patas, ¿cuántos hay de cada uno?, ¿cómo convierto un enunciado en ecuaciones? y ¿cómo sé si mi respuesta tiene sentido?",
        ejemplo="Problema de cabezas y patas: definición de incógnitas, planteamiento, solución y verificación en el contexto.",
        practica="planteamiento de problemas de precios, boletos, edades y perímetros",
        reto="problemas de mezclas y de monedas, comparando el método usado por cada equipo",
        tarea="8 problemas de aplicación resueltos con sistema 2 × 2: incógnitas, ecuaciones, solución y respuesta redactada.",
        dificultad="La mayor dificultad es el planteamiento; se usará siempre el mismo formato: incógnitas, ecuaciones, solución y respuesta."),
    "E7": dict(
        nombre="Esfera 7. Entre ángulos y arcos", corto="Esfera 7", pags=["135-137", "138-142", "143-147"], tema="ángulos inscritos y centrales, y arcos de la circunferencia",
        contexto="Relojes, engranes, rebanadas de pizza y gráficas circulares se entienden con ángulos y arcos de la circunferencia.",
        contenido=["Circunferencia, círculo y esfera", "Traza ángulos centrales e inscritos en una circunferencia.",
                   "Determina y calcula la medida de ángulos inscritos y centrales de una circunferencia, así como del arco de la circunferencia."],
        pda="Determina la medida de ángulos inscritos y centrales, así como de arcos de circunferencia.",
        proposito="trazar ángulos centrales e inscritos y calcular su medida y la del arco que abarcan.",
        keys=["Ángulos inscritos y centrales", "Arcos de circunferencia"], imprimible="Maths Mastery T2_9",
        ppts=["03_GEOMETRIA\\ANGULOS EN EL CIRCULO.ppt", "03_GEOMETRIA\\Circunferencia, Anillo, Arco.ppt"],
        detonadoras="¿Cuántos grados avanza el minutero en 20 minutos?, ¿desde qué butaca del estadio se ve toda la portería con el mismo ángulo? y ¿cuánto mide el borde de una rebanada de pizza?",
        ejemplo="Con compás y transportador: ángulo central de 80° y un inscrito que abarca el mismo arco (40°); longitud del arco como fracción de la circunferencia.",
        practica="trazo y medición de ángulos centrales e inscritos; relación inscrito = central / 2",
        reto="cálculo de arcos y de ángulos en figuras con varios ángulos sobre el mismo arco, incluido el inscrito en una semicircunferencia",
        tarea="8 ejercicios de ángulos central e inscrito y 2 de longitud de arco, con trazo. Traer compás y transportador toda la semana.",
        dificultad="Olvidan que el inscrito es la mitad del central solo si abarcan el mismo arco; se trabajará con trazos propios y medición."),
    # ---- 3er trimestre ----
    "BC3": dict(nombre="Big Challenge T3", corto="Big Challenge T3", tema="medidas de tendencia central, rango y desviación media",
                keys=["Moda, mediana y media", "Rango y desviación media", "Uso de las medidas estadísticas"], imprimible="Maths Mastery T3_1",
                ppts=["06_PROBABILIDAD_Y_ESTADISTICA\\ESTADISTICA, Tablas.ppt", "06_PROBABILIDAD_Y_ESTADISTICA\\DESVIACION MEDIA.ppt"],
                tarea="Con las calificaciones de 15 compañeros: moda, mediana, media, rango y desviación media, y cuál representa mejor al grupo."),
    "T3E1": dict(nombre="Esfera de Exploración 1", corto="Esfera 1", tema="potencias con exponente entero y notación científica",
                 keys=["Productos de potencias de la misma base", "Cociente de potencias de la misma base", "Potencia de una potencia",
                       "Notación científica", "Operaciones con notación científica"], imprimible="Maths Mastery T3_2 y T3_3",
                 ppts=["01_ARITMETICA\\POTENCIAS.ppt", "01_ARITMETICA\\POTENCIAS 1.ppt", "01_ARITMETICA\\POTENCIAS 2.ppt", "01_ARITMETICA\\NOTACION CIENTIFICA.ppt"],
                 tarea="10 ejercicios de leyes de exponentes y 5 de notación científica."),
    "T3E2": dict(nombre="Esfera de Exploración 2", corto="Esfera 2", tema="raíces cuadradas por aproximación",
                 keys=["Raíz de cuadrados perfectos", "Aproximación de raíces cuadradas"], imprimible="Maths Mastery T3_4",
                 ppts=["01_ARITMETICA\\RAICES CUADRADAS ARITMETICO Y BABILONICO.ppt", "01_ARITMETICA\\Raices Cuadradas y Cubicas Aritmeticas.pptx"],
                 tarea="10 raíces cuadradas aproximadas a dos decimales con procedimiento."),
    "T3E3": dict(nombre="Esfera de Exploración 3", corto="Esfera 3", tema="problemas de variación lineal e inversa",
                 keys=["Problemas de variación lineal e inversa I (tablas)", "Problemas de variación lineal e inversa II (gráficas y ecuaciones)"], imprimible="",
                 ppts=["02_ALGEBRA\\VARIACION GRAFICOS INVERSA Y LINEAL.ppt", "05_GEOMETRIA_ANALITICA\\GRAFICAS DE RECTAS  1.ppt", "05_GEOMETRIA_ANALITICA\\GRAFICAS RECTAS 2.ppt"],
                 tarea="8 problemas de variación lineal e inversa con tabla, gráfica y ecuación."),
    "T3E4": dict(nombre="Esfera de Exploración 4", corto="Esfera 4", tema="desigualdades e intervalos en la recta numérica",
                 keys=[], imprimible="Maths Mastery T3_5",
                 ppts=["02_ALGEBRA\\Desigualdades.ppt", "10_LIBRO_PIERRE_FERMAT\\Libro 2 Math y relevos\\Math-DESIGUALDADES.doc"],
                 tarea="10 desigualdades de primer grado con solución en notación de intervalo y en la recta numérica."),
    "T3E5": dict(nombre="Esfera de Exploración 5", corto="Esfera 5", tema="perímetro y área de figuras compuestas con expresiones algebraicas",
                 keys=[], imprimible="Maths Mastery T3_6",
                 ppts=["03_GEOMETRIA\\PERIMETROS Y AREAS 2.ppt", "03_GEOMETRIA\\PERIMETROS Y AREAS 3.ppt", "02_ALGEBRA\\PERIMETROS ALGEBRAICOS.ppt"],
                 tarea="8 figuras compuestas: perímetro y área, 4 numéricas y 4 con expresiones algebraicas."),
    "T3E6": dict(nombre="Esfera de Exploración 6", corto="Esfera 6", tema="teselados",
                 keys=[], imprimible="Maths Mastery T3_7",
                 ppts=["03_GEOMETRIA\\Poligonos Regulares.ppt", "03_GEOMETRIA\\ANGULOS EN POLIGONOS.ppt"],
                 tarea="Diseñar un teselado en hoja cuadriculada con dos polígonos y justificar con la suma de ángulos en un vértice."),
    "T3E7": dict(nombre="Esfera de Exploración 7", corto="Esfera 7", tema="área de figuras compuestas con círculos",
                 keys=[], imprimible="Maths Mastery T3_8",
                 ppts=["03_GEOMETRIA\\AREAS SOMBREADAS.ppt", "03_GEOMETRIA\\AREA DE CIRCULOS.pptx", "03_GEOMETRIA\\Circunferencia, Anillo, Arco.ppt"],
                 tarea="8 áreas sombreadas que combinan cuadrados, triángulos y círculos."),
}

SECCIONES = ["Analizo, Reconozco e Investigo", "Comprendo y Practico (primera parte)", "Practico (resto) y Aplico"]


def _s(u, rol, sec=None, pags=None, hecho=None):
    """Una clase: unidad, rol (1 abre la unidad y se avisan las Keys, 2 intermedia, 3 cierra y se califica)."""
    x = UNIDADES[u] if u else None
    if x and rol and not sec:
        sec = SECCIONES[rol - 1]
        pags = pags or (x.get("pags") or [None] * 3)[rol - 1]
    return dict(u=u, rol=rol, sec=sec, pags=pags, hecho=hecho)


# Semanas que no son «una unidad completa»: lista de clases en orden.
MIXTAS = {
    D(2026, 11, 30): [
        _s(None, 0, hecho="Presentación, lineamientos y portada del trimestre. «HABILIDAD MATEMATICA 1.ppt» resuelta en el cuaderno. "
                          "Última página del libro del 1er trimestre y primeras 2 páginas del libro del 2do trimestre."),
        _s(None, 0, hecho="Termina «HABILIDAD MATEMATICA 1.ppt» en el cuaderno y las siguientes 2 páginas del libro del 2do trimestre."),
        _s("BC2", 1, "Analizo, Reconozco e Investigo (desde donde se quedaron)", "hasta la 37"),
    ],
    D(2026, 12, 7): [_s("BC2", 2), _s("BC2", 3), _s("E1", 1)],
    D(2026, 12, 14): [_s("E1", 2), _s("E1", 3), _s("E2", 1)],
    D(2027, 1, 4): [_s("E2", 2)],
    D(2027, 1, 11): [_s("E2", 3), _s("E3", 1, "Analizo, Reconozco, Investigo y Comprendo", "80-83"), _s("E3", 3, "Practico y Aplico", "84-91")],
}

_E3 = [_s("E3", 1, "Analizo, Reconozco, Investigo y Comprendo", "80-83"), _s("E3", 3, "Practico y Aplico", "84-91")]
# Semanas en que un grupo no lleva lo mismo que el otro (gana sobre MIXTAS).
MIXTAS_GRUPO = {
    (D(2026, 12, 14), "Newton"): [_s("E1", 3, "Comprendo, Practico y Aplico", "54-63")],    # solo el martes 15
    (D(2027, 1, 4), "Newton"): [_s("E2", 1)],                                              # viernes 8
    (D(2027, 1, 11), "Newton"): [_s("E2", 3, "Comprendo, Practico y Aplico", "68-77")] + _E3,
}
# Nota para las observaciones de la planeación en esas semanas.
NOTAS = {
    D(2026, 12, 14): "Newton solo tiene la sesión del martes 15 (miércoles 16 salida académica y viernes 18 sin clases): ese día "
                     "cierra la Esfera 1 con Comprendo, Practico y Aplico, y abre la Esfera 2 al regresar en enero.",
    D(2027, 1, 4): "Newton empieza el viernes 8 con «Sube nivel» (página 62) para cerrar la Esfera 1 y abre la Esfera 2 (Analizo, Reconozco e Investigo), porque en diciembre tuvo dos sesiones menos.",
    D(2027, 1, 11): "Newton une en su primera sesión Comprendo, Practico y Aplico de la Esfera 2; con eso los dos grupos quedan parejos.",
}


def clases(lunes, clave, tipo, n=3, grupo=None):
    """Lista de n clases (dicts de _s) de la semana; [] si la semana es de guía, examen o cierre."""
    if (lunes, grupo) in MIXTAS_GRUPO:
        return MIXTAS_GRUPO[(lunes, grupo)][:n]
    if lunes in MIXTAS:
        return MIXTAS[lunes][:n]
    if tipo not in ("unidad", "unidad2"):
        return []
    out = [_s(clave, 1), _s(clave, 2), _s(clave, 3)]
    if n == 2:  # semana con día festivo: se juntan las dos últimas
        a, b = out[1], out[2]
        pags = f"{a['pags'].split('-')[0]}-{b['pags'].split('-')[-1]}" if a["pags"] else None
        out = [out[0], _s(clave, 3, "Comprendo, Practico y Aplico", pags)]
    return out[:n]


# (lunes de la semana, clave, tipo). tipo: unidad | unidad2 | mixta | guia | examen | cierre
SEMANAS_T2 = [
    (D(2026, 11, 30), "BC2", "mixta"),      # arranque con el nuevo docente
    (D(2026, 12, 7), "BC2", "mixta"),       # termina Big Challenge, abre Esfera 1
    (D(2026, 12, 14), "E1", "mixta"),       # termina Esfera 1, abre Esfera 2
    (D(2027, 1, 4), "E2", "mixta"),         # solo 7 y 8 de enero
    (D(2027, 1, 11), "E3", "mixta"),        # termina Esfera 2 y Esfera 3 completa
    (D(2027, 1, 18), "E4", "unidad"),
    (D(2027, 1, 25), "E5", "unidad"),
    (D(2027, 2, 1), "E6", "unidad"),
    (D(2027, 2, 8), "E7", "unidad"),
    (D(2027, 2, 15), None, "guia"),
    (D(2027, 2, 22), None, "examen"),
    (D(2027, 3, 1), None, "cierre"),
]
REGRESO_ENERO = D(2027, 1, 7)
EXAMENES_T2 = (D(2027, 2, 17), D(2027, 2, 24))
FIN_T2 = D(2027, 3, 5)

# TENTATIVO: el colegio no ha dado fechas del 3er trimestre ni de Semana Santa.
SEMANAS_T3 = [
    (D(2027, 3, 8), "BC3", "unidad"), (D(2027, 3, 15), "BC3", "unidad2"),
    (D(2027, 4, 5), "T3E1", "unidad"), (D(2027, 4, 12), "T3E2", "unidad"), (D(2027, 4, 19), "T3E3", "unidad"),
    (D(2027, 4, 26), "T3E4", "unidad"), (D(2027, 5, 3), "T3E5", "unidad"), (D(2027, 5, 10), "T3E6", "unidad"),
    (D(2027, 5, 17), "T3E7", "unidad"), (D(2027, 5, 24), None, "guia"), (D(2027, 5, 31), None, "examen"),
]

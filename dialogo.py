"""
Gestión de diálogo de varios turnos para TRANSPORTE ESCOLAR y TALLERES COCURRICULARES.

Separación de responsabilidades:
  - El modelo supervisado (modelo.pkl) decide la INTENCIÓN de la pregunta
    (ej. `transporte_escolar`).
  - Este módulo resuelve el DETALLE dentro de esa intención (qué ruta, qué tipo
    de taller) con extracción de entidades por palabras clave, y pide la
    información que falta con una pregunta de seguimiento (slot filling).

Flujo:
  Usuario: "¿hay transporte escolar?"      -> intención transporte_escolar, sin ruta
  Bot:     "¿Qué ruta te interesa? 1…6"    -> el bot queda esperando una ruta
  Usuario: "la 2"                          -> se extrae ruta 02
  Bot:     tabla de paradas y horarios de la Ruta 02

Si la pregunta ya menciona la ruta ("¿a qué hora pasa el pollo por Pedro Escobedo?")
se responde directamente con el detalle, sin preguntar.

Los datos se transcribieron de datos/base_de_conocimiento_oficial_upq.md.
"""

import re

from preprocesamiento import limpiar_texto

# --------------------------------------------------------------------------- #
# Datos: rutas de transporte escolar "El Pollo" (SD 2026)
# Cada parada: (número, horario matutino, horario vespertino, parada)
# --------------------------------------------------------------------------- #
RUTAS = {
    1: {
        "nombre": "Ruta 01 – Avenida de la Luz",
        "paradas": [
            (1, "05:40", "12:40", "Ave. de la Luz esquina Prolongación B. Quintana (Gasolinera Mobil)"),
            (2, "05:42", "12:42", "Ave. de la Luz esquina Calle Zacapoaxtlas (Asturiano)"),
            (3, "05:43", "12:43", "Ave. de la Luz esquina Calle Mayas (Mercadito)"),
            (4, "05:45", "12:45", "Ave. de la Luz esq. Ave. de las Fuentes (Bodega Aurrera)"),
            (5, "05:48", "12:48", "Ave. de la Luz esq. Ave. de la Piedra (Comida China)"),
            (6, "05:52", "12:52", "Lateral 5 de Febrero y Puente Carrillo (Banamex)"),
            (7, "05:58", "12:58", "Lateral 5 de Febrero esq. Zaragoza (Tienda ISSSTE)"),
            (8, "06:30", "13:30", "U.P.Q."),
        ],
        "nota": None,
        "claves": ["avenida de la luz", "av de la luz", "ave de la luz", "zacapoaxtlas", "puente carrillo",
                   "zaragoza", "issste", "mobil", "asturiano"],
    },
    2: {
        "nombre": "Ruta 02 – Pedro Escobedo",
        "paradas": [
            (1, "05:45", "12:45", "Juan Escutia y Carretera Panamericana (La Ermita El Sauz)"),
            (2, "04:46 *(así aparece; probablemente 05:46)*", "12:46", "Calle del Río y Carretera Panamericana (Puente El Sauz)"),
            (3, "05:47", "12:47", "Calle Melchor Ocampo y Carretera Panamericana (Primaria El Sauz)"),
            (4, "05:52", "12:52", "16 de Septiembre y Carretera Panamericana (Cremería Las Palmas)"),
            (5, "05:53", "12:53", "Vicente Guerrero y Carretera Panamericana (Farmacia Guadalajara)"),
            (6, "05:54", "12:54", "Plaza Principal Álvaro Tejeida sobre Avenida Panamericana"),
            (7, "05:55", "12:55", "Calle Independencia y Carretera Panamericana (Jardín de la Luz)"),
            (8, "05:56", "12:56", "Libramiento Bicentenario (Bodega Aurrera)"),
            (9, "05:59", "12:59", "Camino a Lira (Real San Pedro)"),
            (10, "06:00", "13:00", "Fraccionamiento La Roma"),
            (11, "06:03", "13:06", "La Lira (Parada Principal Rosticería)"),
            (12, "06:08", "13:08", "La Venta (Carretera 431 Iglesia Arriba)"),
            (13, "06:13", "13:13", "San Fandila (Carretera 431 Parada Principal)"),
            (14, "06:35", "13:35", "U.P.Q."),
        ],
        "nota": None,
        "claves": ["pedro escobedo", "escobedo", "el sauz", "sauz", "panamericana", "la lira", "lira", "la venta",
                   "san fandila", "fandila", "la roma", "bicentenario"],
    },
    3: {
        "nombre": "Ruta 03 – Paseo Constituyentes",
        "paradas": [
            (1, "05:50", "12:45", "Libramiento Sur Poniente (Tec Milenio)"),
            (2, "05:55", "12:50", "Calle Hércules y Carretera Coroneo (Llantera)"),
            (3, "05:57", "12:52", "Prolongación Constituyentes (Plaza Citadina)"),
            (4, "06:00", "12:55", "Puente de Tejeda (Paradero Plaza Constituyentes)"),
            (5, "06:02", "12:57", "Puente Peatonal San José de los Olvera (Frente a Deportiva UAQ)"),
            (6, "06:05", "13:00", "Lateral Puente Candiles"),
            (7, "06:08", "13:03", "Blvd. de las Américas (Frente a Plaza de Toros)"),
            (8, "06:12", "13:10", "Ave. del Parque (Casa de Materiales San Francisco)"),
            (9, "06:25", "13:25", "El Rosario (OXXO)"),
            (10, "06:35", "13:35", "U.P.Q."),
        ],
        "nota": None,
        "claves": ["constituyentes", "tec milenio", "tecmilenio", "libramiento sur poniente", "coroneo", "hercules",
                   "plaza citadina", "tejeda", "olvera", "candiles", "plaza de toros", "el rosario", "rosario"],
    },
    4: {
        "nombre": "Ruta 04 – Prolongación Bernardo Quintana",
        "paradas": [
            (1, "05:45", "12:43 *(así aparece en el horario oficial)*", "Prolongación Bernardo Quintana (Wal-Mart Geovillas)"),
            (2, "05:47", "12:42", "Prolongación Bernardo Quintana, La Huerta (Bodega Aurrera Express)"),
            (3, "05:49", "12:44", "Plaza del Sol (Farmacia Guadalajara)"),
            (4, "05:51", "12:47", "Plaza Sendero (KFC)"),
            (5, "05:55", "12:51", "Avenida 5 de Febrero (La Obrera)"),
            (6, "05:58", "12:54", "Avenida 5 de Febrero (Puente POES)"),
            (7, "06:03", "12:58", "Lateral Carretera 57 (Mega Comercial)"),
            (8, "06:35", "13:35", "U.P.Q."),
        ],
        "nota": None,
        "claves": ["bernardo quintana", "geovillas", "la huerta", "plaza del sol", "plaza sendero", "sendero",
                   "la obrera", "poes", "carretera 57", "mega comercial"],
    },
    5: {
        "nombre": "Ruta 05 – Pie de la Cuesta",
        "paradas": [
            (1, "05:40", "12:40", "Paseos del Pedregal (Privada Cantera)"),
            (2, "05:42", "12:42", "Pie de la Cuesta – Paradero Colectivo (U.T.E.Q)"),
            (3, "05:44", "12:44", "Calle Diamante y Pie de la Cuesta (Paletería Michoacana)"),
            (4, "05:46", "12:46", "Blvd. de la Nación y Eurípides (OXXO)"),
            (5, "05:48", "12:48", "Tláloc y Pie de la Cuesta (Elektra)"),
            (6, "05:50", "12:50", "Bernardo Quintana y Pie de la Cuesta (Office Max)"),
            (7, "05:53", "12:53", "Plaza del Parque y Prolongación Corregidora"),
            (8, "05:55", "12:55", "Puente Bolaños"),
            (9, "05:58", "12:58", "Bernardo Quintana esquina Los Arcos"),
            (10, "06:35", "13:35", "U.P.Q."),
        ],
        "nota": "Importante: Al iniciar la obra sobre el puente de las vías del tren se revisarán opciones de ruta y horarios.",
        "claves": ["pie de la cuesta", "pedregal", "uteq", "diamante", "blvd de la nacion", "euripides", "tlaloc",
                   "plaza del parque", "corregidora", "bolanos", "los arcos"],
    },
    6: {
        "nombre": "Ruta 06 – Boulevard de las Américas",
        "paradas": [
            (1, "05:45", "12:35", "Misión Mariana (Puente Peatonal)"),
            (2, "05:47", "13:37 *(así aparece; probablemente 12:37)*", "Río Lerma (Parada de camión Telcel)"),
            (3, "05:49", "12:39", "Blvd. de las Américas esq. Ave. Camino Real (Soriana)"),
            (4, "05:50", "12:40", "Blvd. de las Américas esq. Pedro Álvarez (Pinturas Prisa)"),
            (5, "05:52", "12:42", "Blvd. de las Américas esq. José María Lozano (Farmacia Guadalajara)"),
            (6, "05:54", "12:44", "Blvd. de las Américas esq. Costa Rica (Parada de Autobús)"),
            (7, "06:00", "12:52", "Centro Cultural Gómez Morín (Parada de Autobús Constituyentes)"),
            (8, "06:35", "13:35", "U.P.Q."),
        ],
        "nota": None,
        "claves": ["boulevard de las americas", "blvd de las americas", "las americas", "americas", "mision mariana",
                   "rio lerma", "camino real", "costa rica", "gomez morin"],
    },
}

# Palabras que indican el número de ruta
NUMEROS = {
    "1": 1, "01": 1, "uno": 1, "primera": 1, "primer": 1,
    "2": 2, "02": 2, "dos": 2, "segunda": 2,
    "3": 3, "03": 3, "tres": 3, "tercera": 3,
    "4": 4, "04": 4, "cuatro": 4, "cuarta": 4,
    "5": 5, "05": 5, "cinco": 5, "quinta": 5,
    "6": 6, "06": 6, "seis": 6, "sexta": 6,
}

# --------------------------------------------------------------------------- #
# Datos: talleres cocurriculares (Cuatrimestre Septiembre – Diciembre 2026)
# Cada fila: (taller, día, horario, lugar)
# --------------------------------------------------------------------------- #
TALLERES = {
    "deportivos": [
        ("Ajedrez", "Lunes", "14:00 a 15:00", "Anexos de Cafetería"),
        ("Ajedrez", "Lunes", "15:00 a 16:00", "Anexos de Cafetería"),
        ("Ajedrez", "Miércoles", "15:00 a 16:00", "Anexos de Cafetería"),
        ("Ajedrez", "Viernes", "14:00 a 15:00", "Anexos de Cafetería"),
        ("Basquetbol", "Lunes", "13:00 a 14:00", "Cancha 1 de Usos Múltiples"),
        ("Basquetbol", "Lunes", "14:00 a 15:00", "Cancha 1 de Usos Múltiples"),
        ("Basquetbol", "Lunes", "15:00 a 16:00", "Cancha 1 de Usos Múltiples"),
        ("Basquetbol", "Miércoles", "14:00 a 15:00", "Cancha 2 de Usos Múltiples"),
        ("Basquetbol", "Miércoles", "15:00 a 16:00", "Cancha 2 de Usos Múltiples"),
        ("Futbol", "Lunes", "13:00 a 14:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Lunes", "14:00 a 15:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Lunes", "15:00 a 16:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Miércoles", "13:00 a 14:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Miércoles", "14:00 a 15:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Miércoles", "15:00 a 16:00", "Cancha de Futbol Soccer"),
        ("Futbol", "Jueves", "14:00 a 15:00", "Cancha de Futbol Soccer"),
        ("Taekwondo", "Jueves", "14:00 a 15:00", "Salón 2 de TCC"),
        ("Taekwondo", "Jueves", "15:00 a 16:00", "Salón 2 de TCC"),
        ("Tochito Flag", "Martes", "14:00 a 15:00", "Cancha de Futbol Soccer"),
        ("Tochito Flag", "Viernes", "14:00 a 15:00", "Cancha de Futbol Soccer"),
        ("Voleibol", "Martes", "14:00 a 15:00", "Cancha 1 de Usos Múltiples"),
        ("Voleibol", "Martes", "15:00 a 16:00", "Cancha 1 de Usos Múltiples"),
        ("Voleibol", "Jueves", "13:00 a 14:00", "Cancha 2 de Usos Múltiples"),
        ("Voleibol", "Jueves", "14:00 a 15:00", "Cancha 2 de Usos Múltiples"),
        ("Voleibol", "Jueves", "15:00 a 16:00", "Cancha 2 de Usos Múltiples"),
    ],
    "culturales": [
        ("Baile de Salón", "Lunes", "14:00 a 15:00", "Salón 3 de los TCC"),
        ("Baile de Salón", "Miércoles", "14:00 a 15:00", "Salón 3 de los TCC"),
        ("Batería", "Miércoles", "14:00 a 15:00", "Sala 3-D"),
        ("Batería", "Miércoles", "15:00 a 16:00", "Sala 3-D"),
        ("Coro", "Lunes", "14:00 a 15:00", "Sala Isóptica del Edificio C"),
        ("Dibujo", "Martes", "14:00 a 15:00", "Salón de Artes Visuales (LT1)"),
        ("Dibujo", "Martes", "15:00 a 16:00", "Salón de Artes Visuales (LT1)"),
        ("Dibujo", "Miércoles", "15:00 a 16:00", "Salón de Artes Visuales (LT1)"),
        ("Dibujo", "Viernes", "14:00 a 15:00", "Salón de Artes Visuales (LT1)"),
        ("Dibujo", "Viernes", "15:00 a 16:00", "Salón de Artes Visuales (LT1)"),
        ("Folclore", "Martes", "14:00 a 15:00", "Salón 3 de los TCC"),
        ("Folclore", "Martes", "15:00 a 16:00", "Salón 3 de los TCC"),
        ("Folclore", "Jueves", "14:00 a 15:00", "Salón 3 de los TCC"),
        ("Fotografía", "Lunes", "14:00 a 15:00", "Salón de Artes Visuales (LT1)"),
        ("Fotografía", "Lunes", "15:00 a 16:00", "Salón de Artes Visuales (LT1)"),
        ("Fotografía", "Miércoles", "14:00 a 15:00", "Salón de Artes Visuales (LT1)"),
        ("Fotografía", "Jueves", "14:00 a 15:00", "Salón de Artes Visuales (LT1)"),
        ("Fotografía", "Jueves", "15:00 a 16:00", "Salón de Artes Visuales (LT1)"),
        ("Jazz", "Martes", "13:00 a 14:00", "Salón 4 de los TCC"),
        ("Jazz", "Martes", "14:00 a 15:00", "Salón 4 de los TCC"),
        ("Piano", "Lunes", "15:00 a 16:00", "Sala Isóptica del Edificio C"),
        ("Producción Musical", "Martes", "13:00 a 14:00", "Sala Isóptica del Edificio C"),
        ("Yoga", "Lunes", "13:00 a 14:00", "Salón 2 de los TCC"),
        ("Yoga", "Lunes", "15:00 a 16:00", "Salón 2 de los TCC"),
        ("Yoga", "Miércoles", "13:00 a 14:00", "Salón 2 de los TCC"),
    ],
}

# Palabras clave (texto ya limpio, sin acentos) -> nombre del taller como aparece en TALLERES
CLAVES_TALLER = {
    "ajedrez": "Ajedrez", "basquetbol": "Basquetbol", "basquet": "Basquetbol", "basket": "Basquetbol",
    "baloncesto": "Basquetbol", "futbol": "Futbol", "soccer": "Futbol", "taekwondo": "Taekwondo",
    "tochito": "Tochito Flag", "flag": "Tochito Flag", "voleibol": "Voleibol", "volei": "Voleibol",
    "volley": "Voleibol", "voley": "Voleibol", "volleyball": "Voleibol",
    "baile": "Baile de Salón", "bateria": "Batería", "coro": "Coro", "canto": "Coro", "dibujo": "Dibujo",
    "folclore": "Folclore", "folklore": "Folclore", "fotografia": "Fotografía", "foto": "Fotografía",
    "jazz": "Jazz", "piano": "Piano", "produccion musical": "Producción Musical", "yoga": "Yoga",
}
CLAVES_DEPORTIVO = ["deporte", "deportes", "deportivo", "deportivos", "deportiva", "deportivas"]
CLAVES_CULTURAL = ["cultura", "cultural", "culturales", "arte", "artes", "artistico", "artisticos", "musica", "musical"]

# --------------------------------------------------------------------------- #
# Preguntas de seguimiento. El texto exacto sirve también como "marca" en el
# historial: si el último mensaje del bot contiene esta frase, el bot está
# esperando que el usuario elija una ruta / tipo de taller.
# --------------------------------------------------------------------------- #
MARCA_RUTA = "¿Qué ruta te interesa?"
MARCA_TALLER = "¿Te interesan los talleres deportivos o los culturales?"

PREGUNTA_RUTA = (
    "**Transporte escolar \"El Pollo\" (SD 2026)** — hay 6 rutas:\n"
    + "\n".join(f"{n}. {r['nombre'].split('– ')[1]}" for n, r in RUTAS.items())
    + f"\n\n**{MARCA_RUTA}** Escribe el número o el nombre (ej. *\"2\"* o *\"Pedro Escobedo\"*) "
    "y te doy sus paradas y horarios."
)
PREGUNTA_TALLER = (
    "**Talleres cocurriculares (sep–dic 2026)** — hay dos tipos:\n"
    "- **Deportivos:** Ajedrez, Basquetbol, Futbol, Taekwondo, Tochito Flag y Voleibol.\n"
    "- **Culturales:** Baile de Salón, Batería, Coro, Dibujo, Folclore, Fotografía, Jazz, Piano, "
    "Producción Musical y Yoga.\n\n"
    f"**{MARCA_TALLER}** También puedes escribir el nombre de un taller (ej. *\"yoga\"*).\n\n"
    "Si lo que buscas es representar a la UPQ, pregúntame por los **equipos representativos**."
)


# --------------------------------------------------------------------------- #
# Extracción de entidades
# --------------------------------------------------------------------------- #
def _normalizar(texto: str) -> str:
    """Misma limpieza que el modelo, pero SIN quitar stopwords (aquí 'la', 'de' forman parte de nombres)."""
    return f" {limpiar_texto(texto, quitar_stopwords=False)} "


def extraer_ruta(texto: str, esperando: bool = False) -> int | None:
    """
    Devuelve el número de ruta mencionado (1-6) o None.
    - "ruta 3", "ruta 03", "la ruta tres"            -> por número
    - "pedro escobedo", "plaza del sol"              -> por nombre de la ruta o de una parada
    - "2", "la dos" (solo si el bot preguntó la ruta) -> número suelto
    """
    t = _normalizar(texto)
    m = re.search(r" ruta (\w+) ", t)
    if m and m.group(1) in NUMEROS:
        return NUMEROS[m.group(1)]
    # Nombres de ruta o paradas: se elige la clave más larga que coincida (más específica)
    mejor, largo = None, 0
    for n, ruta in RUTAS.items():
        for clave in ruta["claves"]:
            if f" {clave} " in t and len(clave) > largo:
                mejor, largo = n, len(clave)
    if mejor:
        return mejor
    if esperando:
        tokens = t.split()
        if len(tokens) <= 4:  # respuestas cortas como "la 2", "la cuatro por favor"
            for tok in tokens:
                if tok in NUMEROS:
                    return NUMEROS[tok]
    return None


def extraer_taller(texto: str) -> tuple[str | None, str | None]:
    """
    Devuelve (categoria, taller):
      - ("deportivos", "Futbol") si menciona un taller concreto
      - ("culturales", None)     si solo menciona la categoría
      - (None, None)             si no menciona nada
    """
    t = _normalizar(texto)
    for clave in sorted(CLAVES_TALLER, key=len, reverse=True):
        if f" {clave} " in t:
            nombre = CLAVES_TALLER[clave]
            categoria = "deportivos" if any(f[0] == nombre for f in TALLERES["deportivos"]) else "culturales"
            return categoria, nombre
    if any(f" {c} " in t for c in CLAVES_DEPORTIVO):
        return "deportivos", None
    if any(f" {c} " in t for c in CLAVES_CULTURAL):
        return "culturales", None
    return None, None


# --------------------------------------------------------------------------- #
# Formateo de respuestas detalladas
# --------------------------------------------------------------------------- #
def detalle_ruta(n: int) -> str:
    ruta = RUTAS[n]
    filas = "\n".join(f"| {num} | {mat} | {ves} | {parada} |" for num, mat, ves, parada in ruta["paradas"])
    texto = (
        f"**{ruta['nombre']}**\n\n"
        "| No. | Matutino | Vespertino | Parada |\n|:--|:--|:--|:--|\n" + filas
    )
    if ruta["nota"]:
        texto += f"\n\n{ruta['nota']}"
    texto += f"\n\n{MARCA_RUTA} Si quieres ver otra, escribe su número (1–6)."
    return texto


def detalle_talleres(categoria: str, taller: str | None = None) -> str:
    filas = TALLERES[categoria]
    if taller:
        filas = [f for f in filas if f[0] == taller]
        titulo = f"**Taller de {taller}** ({'deportivo' if categoria == 'deportivos' else 'cultural'})"
    else:
        titulo = f"**Talleres {categoria}**"
    tabla = "\n".join(f"| {n} | {d} | {h} | {l} |" for n, d, h, l in filas)
    otra = "culturales" if categoria == "deportivos" else "deportivos"
    return (
        f"{titulo} — cuatrimestre sep–dic 2026\n\n"
        "| Taller | Día | Horario | Lugar |\n|:--|:--|:--|:--|\n" + tabla + "\n\n"
        f"Informes en Cultura y Deporte (ext. 372). ¿Quieres ver también los talleres **{otra}**? "
        "Escribe su tipo o el nombre de un taller."
    )


# --------------------------------------------------------------------------- #
# Estado del diálogo a partir del historial
# --------------------------------------------------------------------------- #
def _texto_mensaje(mensaje) -> str:
    """El historial de Gradio puede traer el contenido como str o como lista de partes."""
    contenido = mensaje.get("content", "") if isinstance(mensaje, dict) else str(mensaje)
    if isinstance(contenido, list):
        return " ".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in contenido)
    return str(contenido)


def estado_pendiente(historial: list) -> str | None:
    """Devuelve 'ruta' o 'taller' si el último mensaje del bot fue una pregunta de seguimiento."""
    for mensaje in reversed(historial or []):
        if isinstance(mensaje, dict) and mensaje.get("role") == "assistant":
            texto = _texto_mensaje(mensaje)
            if MARCA_RUTA in texto:
                return "ruta"
            if MARCA_TALLER in texto or "¿Quieres ver también los talleres" in texto:
                return "taller"
            return None
    return None


def responder_seguimiento(pregunta: str, historial: list) -> str | None:
    """
    Si el bot estaba esperando una ruta / tipo de taller y el usuario la da, devuelve el detalle.
    Si no, devuelve None y la app clasifica la pregunta normalmente (el usuario cambió de tema).
    """
    pendiente = estado_pendiente(historial)
    if pendiente == "ruta":
        n = extraer_ruta(pregunta, esperando=True)
        return detalle_ruta(n) if n else None
    if pendiente == "taller":
        if "representativ" in _normalizar(pregunta):
            return None  # pregunta por equipos representativos, no por talleres: lo resuelve el clasificador
        categoria, taller = extraer_taller(pregunta)
        return detalle_talleres(categoria, taller) if categoria else None
    return None


def responder_intencion(intencion: str, pregunta: str) -> str | None:
    """
    Para las intenciones con diálogo: si la pregunta ya trae el dato, da el detalle;
    si no, hace la pregunta de seguimiento. Para otras intenciones devuelve None.
    """
    if intencion == "transporte_escolar":
        n = extraer_ruta(pregunta)
        return detalle_ruta(n) if n else PREGUNTA_RUTA
    if intencion == "talleres_cocurriculares":
        categoria, taller = extraer_taller(pregunta)
        return detalle_talleres(categoria, taller) if categoria else PREGUNTA_TALLER
    return None

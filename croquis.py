"""
Croquis simplificado del campus UPQ en una imagen de 28 x 28 píxeles.

- Fondo negro (0) y edificios en blanco (1), como una imagen tipo MNIST.
- El edificio buscado se resalta en amarillo; el resto queda en blanco.
- La matriz 28x28 se dibuja con matplotlib (imshow, interpolación 'nearest'),
  escalada para que se vea bien en el chat.

Uso desde el chat:
  "¿dónde está el salón B-102?"  -> resalta el Edificio B, planta baja, salón 02
  "¿dónde está el edificio C?"   -> resalta el Edificio C
  "¿dónde está la sala 3D?"      -> resalta LT1

Formato de los salones:  <EDIFICIO>-<PLANTA><SALÓN>
  EDIFICIO: LT1, A, B, C, D (Biblioteca), CI (CIDEA), CA (CAPTA)
  PLANTA:   1 = planta baja, 2 = planta alta
  SALÓN:    dos dígitos (01, 02, …)
"""

import re
import tempfile
import unicodedata
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # sin ventana: solo se genera el archivo PNG
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

TAMANO = 28
COLOR_FONDO = (0.0, 0.0, 0.0)
COLOR_EDIFICIO = (1.0, 1.0, 1.0)
COLOR_RESALTADO = (1.0, 0.79, 0.05)  # amarillo, como en el croquis de referencia

# --------------------------------------------------------------------------- #
# Edificios: (fila_inicio, fila_fin, col_inicio, col_fin) — rangos de la matriz
# 28x28 (fin exclusivo). Se obtuvieron escalando el croquis de referencia
# (402 x 335 px) a 28 x 28.
# --------------------------------------------------------------------------- #
EDIFICIOS = {
    "C": {"nombre": "Edificio C", "celdas": (2, 5, 14, 18)},
    "CI": {"nombre": "CIDEA", "celdas": (7, 11, 6, 9)},
    "B": {"nombre": "Edificio B", "celdas": (8, 11, 14, 19)},
    "CAF": {"nombre": "Cafetería", "celdas": (6, 11, 22, 25)},
    "CA": {"nombre": "CAPTA", "celdas": (13, 17, 6, 9)},
    "LT1": {"nombre": "LT1", "celdas": (18, 21, 1, 6)},
    "D": {"nombre": "Biblioteca", "celdas": (18, 21, 20, 26)},
    "A": {"nombre": "Edificio A", "celdas": (22, 25, 9, 13)},
}

# Qué hay en cada edificio (información proporcionada por el equipo)
DESCRIPCION = {
    "A": "Aulas. En la **planta alta** está el **Centro de Idiomas**.",
    "B": "Aulas, **salas isópticas** y **salones de cómputo**.",
    "C": "Aulas, **salas isópticas**, **salones de cómputo** y el **laboratorio de redes**.",
    "CI": "**Talleres de la carrera de Tecnología Automotriz**.",
    "CA": "**Talleres de la carrera de Tecnología Automotriz**.",
    "LT1": "La **sala 3D**, el Salón de Artes Visuales y **laboratorios de Manufactura**.",
    "D": "Servicios de biblioteca (salas, computadoras y libros). En el primer piso está la **Dirección de Vinculación**.",
    "CAF": "Cafetería principal.",
}

# Palabras con las que el usuario puede referirse a un edificio (texto normalizado)
ALIAS_EDIFICIO = {
    "edificio a": "A", "edificio b": "B", "edificio c": "C", "edificio d": "D",
    "biblioteca": "D", "cidea": "CI", "capta": "CA", "lt1": "LT1", "lt 1": "LT1",
    "cafeteria": "CAF",
}

# Lugares dentro de los edificios -> edificios donde están
LUGARES = {
    "laboratorio de redes": ["C"], "lab de redes": ["C"],
    "sala isoptica": ["B", "C"], "salas isopticas": ["B", "C"],
    "salon de computo": ["B", "C"], "salones de computo": ["B", "C"], "sala de computo": ["B", "C"],
    "centro de computo": ["B", "C"],
    "sala 3d": ["LT1"], "sala 3 d": ["LT1"],
    "laboratorio de manufactura": ["LT1"], "laboratorios de manufactura": ["LT1"],
    "artes visuales": ["LT1"],
    "taller de automotriz": ["CI", "CA"], "talleres de automotriz": ["CI", "CA"],
    "talleres automotrices": ["CI", "CA"], "taller automotriz": ["CI", "CA"],
    "centro de idiomas": ["A"], "vinculacion": ["D"],
}

PALABRAS_UBICACION = ("donde", "ubica", "encuentr", "croquis", "mapa", "como llego", "en que parte", "localiza")

# Código de salón: prefijo + guion + planta + 2 dígitos (ej. B-102, LT1-205, CI-110)
PATRON_SALON = re.compile(r"(?<![a-z0-9])(lt1|ci|ca|a|b|c|d)\s*-\s*(\d)(\d{2})(?!\d)")
# Sin guion solo si va precedido de "salón/aula" (ej. "salon b102")
PATRON_SALON_SIN_GUION = re.compile(r"(?:salon|aula)\s+(lt1|ci|ca|a|b|c|d)\s*(\d)(\d{2})(?!\d)")
# Cualquier otro código con forma de salón, para avisar que el edificio no existe (ej. E-101)
PATRON_SALON_DESCONOCIDO = re.compile(r"(?<![a-z0-9])([a-z]{1,3}\d?)\s*-\s*(\d{3})(?!\d)")


def _normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return " " + re.sub(r"[^a-z0-9\-\s]", " ", texto) + " "


# --------------------------------------------------------------------------- #
# Imagen
# --------------------------------------------------------------------------- #
def matriz_croquis(resaltar: list[str] | None = None) -> np.ndarray:
    """
    Devuelve la imagen 28x28 en escala de grises (0 = fondo, 1 = edificio, 2 = resaltado).
    Es la representación "cruda" del croquis, igual que una imagen tipo MNIST.
    """
    resaltar = resaltar or []
    img = np.zeros((TAMANO, TAMANO), dtype=np.uint8)
    for clave, edificio in EDIFICIOS.items():
        f0, f1, c0, c1 = edificio["celdas"]
        img[f0:f1, c0:c1] = 2 if clave in resaltar else 1
    return img


def generar_imagen(resaltar: list[str] | None = None, ruta: str | Path | None = None) -> str:
    """Dibuja la matriz 28x28 con matplotlib y la guarda como PNG. Devuelve la ruta del archivo."""
    img = matriz_croquis(resaltar)
    rgb = np.zeros((TAMANO, TAMANO, 3))
    rgb[img == 0] = COLOR_FONDO
    rgb[img == 1] = COLOR_EDIFICIO
    rgb[img == 2] = COLOR_RESALTADO

    fig, ax = plt.subplots(figsize=(3.2, 3.2), dpi=100)
    ax.imshow(rgb, interpolation="nearest")
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)

    if ruta is None:
        carpeta = Path(tempfile.gettempdir()) / "polia_croquis"
        carpeta.mkdir(exist_ok=True)
        nombre = "_".join(sorted(resaltar)) if resaltar else "campus"
        ruta = carpeta / f"croquis_{nombre}.png"
    fig.savefig(ruta, facecolor="black")
    plt.close(fig)
    return str(ruta)


# --------------------------------------------------------------------------- #
# Interpretación de la pregunta
# --------------------------------------------------------------------------- #
def buscar_salon(texto: str) -> dict | None:
    """Detecta un código de salón. Devuelve un dict con el resultado o un error descriptivo."""
    t = _normalizar(texto)
    m = PATRON_SALON.search(t) or PATRON_SALON_SIN_GUION.search(t)
    if m:
        prefijo, planta, numero = m.group(1).upper(), int(m.group(2)), m.group(3)
        codigo = f"{prefijo}-{planta}{numero}"
        if planta not in (1, 2):
            return {"error": f"El salón **{codigo}** no es válido: después del guion la planta solo puede ser "
                             "**1** (planta baja) o **2** (planta alta)."}
        return {"codigo": codigo, "edificio": prefijo, "planta": planta, "salon": numero}
    m = PATRON_SALON_DESCONOCIDO.search(t)
    if m:
        return {"error": f"No reconozco el edificio **{m.group(1).upper()}**. Los códigos de salón empiezan con: "
                         "**LT1**, **A**, **B**, **C**, **D** (Biblioteca), **CI** (CIDEA) o **CA** (CAPTA)."}
    return None


def buscar_edificios(texto: str) -> list[str]:
    """Detecta edificios o lugares (laboratorio de redes, sala 3D…) mencionados en el texto."""
    t = _normalizar(texto)
    for lugar in sorted(LUGARES, key=len, reverse=True):
        if f" {lugar} " in t or f" {lugar}s " in t:
            return LUGARES[lugar]
    encontrados = []
    for alias, clave in ALIAS_EDIFICIO.items():
        if f" {alias} " in t and clave not in encontrados:
            encontrados.append(clave)
    return encontrados


def pide_ubicacion(texto: str) -> bool:
    t = _normalizar(texto)
    return any(p in t for p in PALABRAS_UBICACION)


def responder(texto: str, intencion: str | None = None) -> tuple[str, str] | None:
    """
    Devuelve (texto_respuesta, ruta_imagen) si la pregunta es sobre ubicar un salón o un edificio;
    None si no aplica.
      - Un código de salón (B-102) siempre activa el croquis.
      - Un edificio o lugar activa el croquis si la intención es mapa_campus o si la pregunta pide
        una ubicación ("¿dónde está…?"), para no interferir con preguntas como "horario de la biblioteca".
    """
    salon = buscar_salon(texto)
    if salon:
        if "error" in salon:
            return salon["error"], generar_imagen()
        clave = salon["edificio"]
        planta = "planta baja" if salon["planta"] == 1 else "planta alta"
        texto_resp = (
            f"El salón **{salon['codigo']}** está en **{EDIFICIOS[clave]['nombre']}**, **{planta}**, "
            f"salón número **{salon['salon']}** (resaltado en amarillo en el croquis).\n\n"
            f"En {EDIFICIOS[clave]['nombre']}: {DESCRIPCION[clave]}"
        )
        return texto_resp, generar_imagen([clave])

    edificios = buscar_edificios(texto)
    if edificios and (intencion == "mapa_campus" or pide_ubicacion(texto)):
        nombres = " y ".join(f"**{EDIFICIOS[e]['nombre']}**" for e in edificios)
        lineas = [f"Te marco {nombres} en amarillo en el croquis."]
        lineas += [f"- **{EDIFICIOS[e]['nombre']}:** {DESCRIPCION[e]}" for e in edificios]
        return "\n".join(lineas), generar_imagen(edificios)

    if intencion == "mapa_campus":
        return (
            "Este es el croquis general del campus. Pregúntame por un edificio (ej. *\"¿dónde está el edificio C?\"*) "
            "o por un salón (ej. *\"¿dónde está el B-102?\"*) y te lo marco.\n\n"
            "**Códigos de salón:** LT1, A, B, C, D (Biblioteca), CI (CIDEA) y CA (CAPTA), seguidos de guion, la planta "
            "(1 = baja, 2 = alta) y el número de salón. Ejemplo: **C-205** = Edificio C, planta alta, salón 05."
        ), generar_imagen()
    return None


if __name__ == "__main__":
    # Genera imágenes de ejemplo en la carpeta actual
    for ejemplo in ([], ["B"], ["CI", "CA"]):
        print(generar_imagen(ejemplo, f"croquis_{'_'.join(ejemplo) or 'campus'}.png"))
    print(matriz_croquis(["B"]))

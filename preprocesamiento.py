"""
Preprocesamiento de texto compartido por el notebook, el script de entrenamiento y la app.

Usar exactamente la misma función de limpieza en entrenamiento e inferencia evita
el "training-serving skew": si el modelo aprendió con texto sin acentos y en
minúsculas, la pregunta del usuario debe llegar al vectorizador igual.
"""

import re
import unicodedata

# Stopwords en español (lista propia, sin depender de descargas de NLTK).
# Se excluyen a propósito los interrogativos (qué, cuándo, dónde, cuánto, cómo…)
# y la negación "no", porque distinguen intenciones: "¿cuándo inicia?" (calendario)
# vs "¿dónde está?" (ubicación) vs "no puedo entrar" (contraseña).
STOPWORDS_ES = {
    "a", "al", "algo", "algun", "alguna", "algunas", "alguno", "algunos", "ante", "antes", "aqui", "asi",
    "aun", "bien", "cada", "con", "contra", "de", "del", "desde", "dice", "e", "el", "ella", "ellas",
    "ellos", "en", "entre", "era", "eres", "es", "esa", "esas", "ese", "eso", "esos", "esta", "estan",
    "estas", "este", "esto", "estos", "fue", "ha", "hace", "hacia", "han", "hasta", "la", "las", "le",
    "les", "lo", "los", "me", "mi", "mis", "mucho", "muy", "nos", "o", "os", "otra", "otro", "para",
    "pero", "por", "porque", "pues", "se", "ser", "si", "sin", "sobre", "son", "su", "sus", "tambien",
    "te", "ti", "tu", "tus", "u", "un", "una", "unas", "uno", "unos", "y", "ya", "yo", "oye", "favor",
    "upq", "universidad", "politecnica", "queretaro",
}


def quitar_acentos(texto: str) -> str:
    """Elimina tildes y diacríticos (á→a, ñ→n) usando normalización Unicode NFD."""
    normalizado = unicodedata.normalize("NFD", texto)
    return "".join(c for c in normalizado if unicodedata.category(c) != "Mn")


def limpiar_texto(texto: str, quitar_stopwords: bool = True) -> str:
    """
    Pipeline de limpieza:
      1. minúsculas
      2. quitar acentos
      3. eliminar signos de puntuación, emojis y caracteres especiales (se conservan letras y dígitos)
      4. colapsar espacios
      5. (opcional) eliminar stopwords
    """
    if not isinstance(texto, str):
        return ""
    texto = texto.lower()
    texto = quitar_acentos(texto)
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    if quitar_stopwords:
        texto = " ".join(t for t in texto.split() if t not in STOPWORDS_ES)
    return texto

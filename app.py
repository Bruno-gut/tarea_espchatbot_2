"""
Pol-IA — interfaz de chat del asistente virtual de la UPQ (Gradio).

Este script NO entrena nada: solo
  1. carga el modelo y el vectorizador ya entrenados (modelos/*.pkl),
  2. recibe la pregunta del usuario,
  3. aplica la lógica de fallback (clase de rechazo + umbral de confianza),
  4. devuelve la respuesta oficial. Para transporte y talleres, dialogo.py pregunta
     primero qué ruta / qué tipo de taller y luego desglosa los horarios.

Ejecutar:
    python app.py        ->  abre http://127.0.0.1:7860
"""

import base64
import json
from pathlib import Path

import gradio as gr
import joblib

import croquis
import dialogo
from preprocesamiento import limpiar_texto

DIR_MODELOS = Path(__file__).resolve().parent / "modelos"

modelo = joblib.load(DIR_MODELOS / "modelo.pkl")
vectorizador = joblib.load(DIR_MODELOS / "vectorizador.pkl")
respuestas = json.loads((DIR_MODELOS / "respuestas.json").read_text(encoding="utf-8"))
config = json.loads((DIR_MODELOS / "config.json").read_text(encoding="utf-8"))

UMBRAL = config["umbral_confianza"]
CLASE_RECHAZO = config["clase_rechazo"]

MENSAJE_FALLBACK = (
    "No estoy seguro de haber entendido tu pregunta. ¿Puedes reformularla con otras palabras?\n\n"
    "Puedo ayudarte con: **carreras (mapa curricular, misión y visión de cada una), duración de las carreras, "
    "posgrados, admisión, equivalencia, movilidad, becas, calendario escolar, servicio social, estancias y estadías, "
    "formación dual y bolsa de trabajo, titulación, costos y cuotas, seguro facultativo, uso del SII (calificaciones, "
    "pagos, alta y baja de materias, CAAL), orientación educativa, casilleros, biblioteca, horarios de atención, "
    "préstamo de balones, Centro de Idiomas, talleres, equipos representativos, transporte escolar, mapa del campus "
    "y directorio**.\n\n"
    "También puedes consultar https://www.upq.mx o llamar al (442) 101 9000."
)


def clasificar(pregunta: str) -> tuple[str, float]:
    """Devuelve (intención más probable, confianza = probabilidad máxima)."""
    vector = vectorizador.transform([limpiar_texto(pregunta)])
    probabilidades = modelo.predict_proba(vector)[0]
    indice = probabilidades.argmax()
    return modelo.classes_[indice], float(probabilidades[indice])


def responder(pregunta: str, historial: list | None = None) -> dict:
    """Aplica la lógica de fallback y arma la respuesta final."""
    # 1) ¿El bot hizo una pregunta de seguimiento (qué ruta / qué tipo de taller) y el usuario la contestó?
    seguimiento = dialogo.responder_seguimiento(pregunta, historial or [])
    if seguimiento:
        intencion = {"ruta": "transporte_escolar", "taller": "talleres_cocurriculares"}[
            dialogo.estado_pendiente(historial or [])]
        return {"intencion": intencion, "confianza": 1.0, "fallback": False, "texto": seguimiento,
                "origen": "seguimiento del diálogo"}

    if not limpiar_texto(pregunta):
        return {"intencion": None, "confianza": 0.0, "fallback": True, "texto": MENSAJE_FALLBACK,
                "origen": "fallback"}

    # 2) Clasificación supervisada de la intención
    intencion, confianza = clasificar(pregunta)

    # 3) Croquis: un código de salón (B-102) o "¿dónde está el edificio C?" genera la imagen 28x28
    ubicacion = croquis.responder(pregunta, intencion if confianza >= UMBRAL else None)
    if ubicacion:
        texto, imagen = ubicacion
        return {"intencion": "mapa_campus", "confianza": confianza, "fallback": False, "texto": texto,
                "origen": "croquis del campus", "imagen": imagen}

    if intencion == CLASE_RECHAZO:
        # El modelo reconoció con seguridad que la pregunta es ajena a la UPQ
        texto, fallback = respuestas[CLASE_RECHAZO], True
    elif confianza < UMBRAL:
        # El modelo no está seguro: preferimos pedir que reformule antes que dar información equivocada
        texto, fallback = MENSAJE_FALLBACK, True
    else:
        # 4) Transporte y talleres: detalle directo si la pregunta trae la ruta/taller; si no, pregunta de seguimiento
        texto, fallback = dialogo.responder_intencion(intencion, pregunta) or respuestas[intencion], False

    origen = "fallback" if fallback else "respuesta oficial"
    return {"intencion": intencion, "confianza": confianza, "fallback": fallback, "texto": texto, "origen": origen}


def chat(mensaje: str, historial: list):
    r = responder(mensaje, historial)
    detalle = r["origen"]
    pie = f"\n\n<sub>intención: `{r['intencion']}` · confianza: {r['confianza']:.0%} · {detalle}</sub>"
    if r.get("imagen"):
        # Dos mensajes: el texto y la imagen del croquis
        return [r["texto"] + pie, gr.Image(value=r["imagen"], show_label=False)]
    return r["texto"] + pie


# --------------------------------------------------------------------------- #
# Interfaz: Pol-IA, con detalles en rojo (color institucional de la UPQ)
# --------------------------------------------------------------------------- #
ROJO_UPQ = "#B5121B"

CSS = f"""
#encabezado {{ display: flex; align-items: center; gap: 18px; border-left: 6px solid {ROJO_UPQ};
               padding: 6px 0 6px 16px; margin-bottom: 4px; }}
#encabezado img {{ width: 84px; height: 84px; flex-shrink: 0; border-radius: 50%; object-fit: cover; }}
#encabezado h1 {{ color: {ROJO_UPQ}; font-size: 2.1rem; font-weight: 800; margin: 0; letter-spacing: .5px; }}
#encabezado h1 span {{ color: inherit; opacity: .55; font-weight: 700; }}
#encabezado p {{ margin: 4px 0 0; opacity: .85; }}
.bot strong, .bot b {{ color: {ROJO_UPQ}; }}
.bot table th {{ background: {ROJO_UPQ} !important; color: #fff !important; }}
.dark .bot strong, .dark .bot b {{ color: #ff6b72; }}
footer {{ display: none !important; }}
"""

# El logo se incrusta en base64 para no depender de permisos de archivos del servidor de Gradio
RUTA_LOGO = Path(__file__).resolve().parent / "assets" / "logo_upq.png"
LOGO_B64 = base64.b64encode(RUTA_LOGO.read_bytes()).decode("ascii")

ENCABEZADO = f"""
<div id="encabezado">
  <img src="data:image/png;base64,{LOGO_B64}" alt="Logo UPQ">
  <div>
    <h1>Pol-IA <span>· UPQ</span></h1>
    <p>Asistente virtual de la <b style="color:{ROJO_UPQ}">Universidad Politécnica de Querétaro</b>.</p>
  </div>
</div>
"""

with gr.Blocks(title="Pol-IA · Asistente UPQ", fill_height=True) as demo:
    gr.HTML(ENCABEZADO)
    gr.ChatInterface(
        fn=chat,
        examples=[
            "¿Qué materias se ven en Mecatrónica?",
            "¿Qué rutas de transporte hay?",
            "¿Qué talleres hay?",
            "¿Cuánto cuesta la reinscripción?",
            "¿Cómo tramito el seguro facultativo?",
            "¿Qué equipos representativos hay?",
            "Olvidé mi contraseña del SII",
            "¿Por qué te llamas Pol-IA?",
            "¿Dónde está el salón B-102?",
        ],
        chatbot=gr.Chatbot(height=540, placeholder="Hola, soy **Pol-IA**. Escribe tu pregunta sobre la UPQ."),
        textbox=gr.Textbox(placeholder="Ej. ¿Cómo hago mi servicio social?", submit_btn=True),
    )


if __name__ == "__main__":
    demo.launch(
        theme=gr.themes.Soft(primary_hue="red", secondary_hue="red", neutral_hue="slate"),
        css=CSS,
        footer_links=[],  # sin "Usar vía API", "Construido con Gradio" ni "Configuración"
    )

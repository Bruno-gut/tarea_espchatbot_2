"""
Construcción del corpus de entrenamiento del chatbot UPQ.

Cada intención tiene:
  - una RESPUESTA OFICIAL redactada a partir de `base_de_conocimiento_oficial_upq.md`
  - una lista de VARIANTES de pregunta (≥ 20) redactadas a mano, con distintos
    estilos de escritura (formal, informal, sin acentos, con faltas leves),
    para que el modelo aprenda a generalizar.

Ejecutar:
    python datos/construir_corpus.py

Salida:
    datos/corpus_upq.csv  con columnas: texto, intencion, respuesta
"""

import sys
from pathlib import Path

import pandas as pd

# Las intenciones con diálogo (transporte y talleres) usan como respuesta la
# pregunta de seguimiento definida en dialogo.py, para no duplicar textos.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from dialogo import PREGUNTA_RUTA, PREGUNTA_TALLER  # noqa: E402

INTENCIONES = {
    # ------------------------------------------------------------------ #
    "saludo": {
        "respuesta": (
            "¡Hola! Soy **Pol-IA**, el asistente virtual de la **Universidad Politécnica de Querétaro (UPQ)**.\n\n"
            "Puedo ayudarte con: carreras, admisión, becas, costos, calendario escolar, servicio social, "
            "estancias y estadías, titulación, seguro facultativo, uso del SII, Centro de Idiomas, talleres, "
            "equipos representativos, transporte escolar, biblioteca y más. ¿Qué te gustaría saber?"
        ),
        "variantes": [
            "hola", "hola buenos dias", "buenas tardes", "buenas noches", "hey que tal",
            "que onda", "holi", "saludos", "buen dia", "hola como estas",
            "hola necesito ayuda", "hola bot", "oye me puedes ayudar", "hola polia", "hola pol-ia",
            "que puedes hacer", "en que me puedes ayudar", "que tipo de preguntas respondes",
            "hola asistente de la upq", "hello", "hi", "buenas", "hola que tal estas",
            "hola me ayudas con una duda", "ayuda por favor", "hola tengo una pregunta",
        ],
    },
    # ------------------------------------------------------------------ #
    "despedida": {
        "respuesta": (
            "¡Con gusto!  Si tienes otra duda sobre la UPQ, aquí estaré. "
            "También puedes consultar https://www.upq.mx o llamar al (442) 101 9000. ¡Éxito!"
        ),
        "variantes": [
            "gracias", "muchas gracias", "adios", "bye", "hasta luego", "nos vemos",
            "gracias por la informacion", "muy amable", "eso es todo gracias", "ok gracias",
            "perfecto gracias", "chao", "hasta pronto", "te agradezco", "excelente gracias por tu ayuda",
            "listo ya me quedo claro", "gracias bot", "me sirvio mucho gracias", "que tengas buen dia",
            "ya no tengo mas dudas", "mil gracias", "gracias, adios", "fue de mucha ayuda",
            "ok entendido gracias", "bye bye",
        ],
    },
    # ------------------------------------------------------------------ #
    "contacto_ubicacion": {
        "respuesta": (
            "**Datos de contacto de la UPQ**\n"
            "- **Dirección:** Carretera Estatal 420 s/n, El Marqués, Querétaro, C.P. 76240.\n"
            "- **Teléfono (conmutador):** (442) 101 9000.\n"
            "- **Sitio web:** https://www.upq.mx\n"
            "- **SII alumnos:** https://sistemaintegral.upq.edu.mx/alumnos.php/\n"
            "- **Redes sociales:** @UPQoficial / @SoyUPQ\n"
            "- **Rectora:** Diana Pérez Mejía.\n"
            "- El campus es un espacio **libre de humo**."
        ),
        "variantes": [
            "donde esta la universidad", "cual es la direccion de la upq", "donde se ubica la upq",
            "como llego a la upq", "en que municipio esta la universidad", "cual es el telefono de la upq",
            "numero de telefono de la universidad", "como me comunico con la universidad",
            "cual es la pagina web de la upq", "pagina oficial de la upq", "redes sociales de la upq",
            "tienen facebook o instagram", "cual es el codigo postal de la upq", "quien es la rectora",
            "quien dirige la universidad", "datos de contacto de la upq", "dónde queda la politécnica de querétaro",
            "la upq esta en el marques", "ubicacion del campus", "en que carretera esta la upq",
            "cual es el conmutador", "a que numero llamo para informes", "link del sistema integral",
            "se puede fumar en el campus", "direccion completa de la universidad politecnica de queretaro",
        ],
    },
    # ------------------------------------------------------------------ #
    "directorio_extensiones": {
        "respuesta": (
            "**Directorio** — Conmutador (442) 101 9000, después marca la extensión:\n"
            "- Rectoría: 101 · Secretaría Administrativa: 201 · Recursos Humanos: 206 · **Caja: 211**\n"
            "- Secretaría Académica: 301 · Dirección de Investigación y Posgrado: 330\n"
            "- Mecatrónica: 311 · Manufactura Avanzada: 319 · Administración: 322 · Comercio Internacional y Aduanas: 324\n"
            "- Datos e IA: 336 · Tecnologías de la Información: 337 · Tecnología Automotriz: 341\n"
            "- **Servicios Estudiantiles:** 352, 353, 354 (soporte SII: 903, 945, 947) · Titulación: 356\n"
            "- Biblioteca: 361 · Orientación Educativa: 365 · Desarrollo Humano: 371 · Cultura y Deporte: 372\n"
            "- Vinculación Productiva: 402 · Centro de Idiomas: 403 · Vinculación Académica: 405 · Dirección de Vinculación: 406\n"
            "- Comunicación y Difusión: 407 · Lengua Extranjera: 408 · Jurídico: 501 · Dirección de TIC: 602 · Planeación: 886"
        ),
        "variantes": [
            "cual es la extension de servicios estudiantiles", "extension de caja", "directorio telefonico de la upq",
            "que extension tiene la biblioteca", "extension de la direccion de mecatronica",
            "a que extension marco para titulacion", "numero de extension de recursos humanos",
            "extension de orientacion educativa", "como contacto a la direccion de carrera de idia",
            "extension de vinculacion", "extension de rectoria", "telefono de la direccion de tecnologias de la informacion",
            "cual es la ext de cultura y deporte", "extensiones de los departamentos", "extension de juridico",
            "extension de la secretaria academica", "extension de posgrado", "extension de la carrera de automotriz",
            "a que area llamo para hablar con administracion", "numero de la direccion de comercio internacional",
            "extension de desarrollo humano", "extension de comunicacion y difusion", "directorio de areas de la universidad",
            "ext de planeacion", "extension del departamento de tic",
        ],
    },
    # ------------------------------------------------------------------ #
    "historia_identidad": {
        "respuesta": (
            "**Historia e identidad UPQ**\n"
            "- La UPQ tiene **19 años de historia** y una comunidad de **7,000 egresados**.\n"
            "- Todas sus ingenierías y licenciaturas están **acreditadas** como programas de calidad, con **acento automotriz**.\n"
            "- Programa **STEM: Women in UPQ** para impulsar a más mujeres en ingeniería y ciencias.\n"
            "- Más de **2,000 oportunidades** en su Bolsa de Trabajo y Programa de Formación Dual.\n"
            "- **Infraestructura:** Laboratorio de Vehículos Eléctricos, Fábrica de Ideas, Laboratorio de Cómputo Especializado "
            "y Laboratorio de Redes y Telecomunicaciones.\n"
            "- **Mascotas:** **Polo y Poli**, dos cardenales inspirados en el *Mosquero Cardenal* (*Pyrocephalus rubinus*, "
            "'cabeza de fuego de color rubí'), ave de plumaje rojo que vive cerca del campus."
        ),
        "variantes": [
            "cuantos años tiene la upq", "historia de la universidad", "cuantos egresados tiene la upq",
            "como se llama la mascota de la upq", "quienes son polo y poli", "que animal es la mascota",
            "que es el mosquero cardenal", "por que la mascota es un cardenal", "la upq esta acreditada",
            "las carreras estan acreditadas", "que laboratorios tiene la upq", "tienen laboratorio de vehiculos electricos",
            "que es la fabrica de ideas", "que es stem women in upq", "hay programas para mujeres en ingenieria",
            "que infraestructura tiene la universidad", "cuando se fundo la upq", "nombre cientifico del ave de la mascota",
            "cual es el enfoque de la universidad", "por que se dice que la upq tiene acento automotriz",
            "cuantas oportunidades de empleo ofrece la upq", "cuentame sobre la upq", "que es la upq",
            "datos curiosos de la universidad", "trayectoria de la politecnica de queretaro",
        ],
    },
    # ------------------------------------------------------------------ #
    "mision_vision_valores": {
        "respuesta": (
            "**Filosofía institucional**\n"
            "- **Misión:** Institución Pública de Educación Superior con oferta educativa de calidad, visión global y "
            "acento Automotriz, que forma capital humano agente de cambio vinculado al sector productivo (Industria 4.0, "
            "economía circular, innovación y responsabilidad social).\n"
            "- **Visión 2030:** Ser la Institución de Educación Superior más grande del subsistema tecnológico y politécnico "
            "con acento Automotriz, con excelencia educativa, desarrollo tecnológico, científico y de energías limpias.\n"
            "- **Valores:** Transparencia, Servicio, Igualdad, Responsabilidad, Respeto, Honradez, Liderazgo, Generosidad, "
            "Justicia, Colaboración, Empatía, Puntualidad, Solidaridad y Gratitud.\n"
            "- **Objetivos de calidad:** Calidad, Enfoque al cliente, Pertinencia y Mejora continua."
        ),
        "variantes": [
            "cual es la mision de la upq", "cual es la vision de la universidad", "valores de la upq",
            "que valores tiene la universidad", "mision y vision", "cual es la vision 2030",
            "politica de calidad de la upq", "objetivos de calidad", "filosofia institucional",
            "que busca ser la upq en 2030", "cuales son los valores institucionales", "mision de la politecnica",
            "la upq tiene sistema de gestion de calidad", "que significa el valor de igualdad en la upq",
            "metas de la universidad a futuro", "cual es el proposito de la universidad", "vision institucional",
            "dime la mision", "valores que promueve la upq", "que es la politica de calidad",
            "cuantos valores institucionales hay", "la universidad tiene objetivos de calidad",
            "ideales de la upq", "principios de la universidad", "mision vision y valores de la upq",
        ],
    },
    # ------------------------------------------------------------------ #
    "calendario_escolar": {
        "respuesta": (
            "**Calendario escolar 2026-2027**\n"
            "- **Sep–Dic 2026:** 1 sep – 18 dic 2026. Reinscripción 1–4 sep. Vacaciones 21–31 dic. "
            "Último día de baja voluntaria: 4 dic. Días no laborables: 1 y 2 nov, 16 nov y 25 dic.\n"
            "- **Ene–Abr 2027:** 11 ene – 23 abr 2027. Reinscripción 4–8 ene (extemporánea 11–15 ene). "
            "Vacaciones 1–7 ene y 29–31 mar. Baja temporal hasta 4 feb; baja voluntaria hasta 9 abr.\n"
            "- **May–Ago 2027:** 3 may – 20 ago 2027. Reinscripción 3–7 may. Vacaciones 16–20 ago.\n"
            "- **Pago ETC:** 25 sep 2026 · 28 ene 2027 · 28 may 2027."
        ),
        "variantes": [
            "cuando inicia el cuatrimestre", "cuando empiezan las clases", "cuando terminan las clases",
            "cuando son las vacaciones de diciembre", "fechas de reinscripcion", "cuando es la reinscripcion de enero",
            "calendario escolar", "cuando es el periodo vacacional", "cuando inicia el cuatrimestre enero abril",
            "ultimo dia para dar de baja una materia", "cuando es la baja temporal", "fecha limite de baja voluntaria",
            "dias festivos de la upq", "que dias no hay clases", "cuando son los parciales",
            "cuando se capturan calificaciones finales", "fecha limite de pago de etc", "cuando se paga el recursamiento",
            "fechas de alta y baja de asignaturas", "cuando acaba el cuatrimestre septiembre diciembre",
            "cuando regresamos de vacaciones", "hay clases el 16 de noviembre", "cuando inicia mayo agosto",
            "reinscripcion extemporanea", "cuando es semana santa en la upq",
        ],
    },
    # ------------------------------------------------------------------ #
    "oferta_educativa": {
        "respuesta": (
            "**Oferta educativa (7 programas, 10 cuatrimestres con título intermedio de TSU en el 6.º)**\n"
            "1. **Ingeniería en Mecatrónica** — TSU en Automatización.\n"
            "2. **Ingeniería en Tecnologías de la Información e Innovación Digital** — TSU en Desarrollo de Software Multiplataforma.\n"
            "3. **Ingeniería en Tecnología Automotriz** — TSU en Tecnología Automotriz.\n"
            "4. **Ingeniería en Datos e Inteligencia Artificial** — TSU en Ciencia de Datos.\n"
            "5. **Ingeniería en Manufactura Avanzada** — TSU en Procesos de Fabricación.\n"
            "6. **Licenciatura en Administración** — TSU en Gestión del Capital Humano.\n"
            "7. **Licenciatura en Comercio Internacional y Aduanas** — TSU en Procesos Logísticos.\n\n"
            "Todos los programas están acreditados. Los cuatrimestres 6.º y 10.º son de **Estadía** en empresa.\n\n"
            "Pregúntame por una carrera en específico (ej. *\"¿qué se ve en Mecatrónica?\"*) para ver su misión, "
            "visión, perfil y mapa curricular."
        ),
        # Solo preguntas GENERALES sobre la oferta. Las preguntas sobre una carrera
        # concreta viven en las intenciones carrera_* y las de duración/TSU en
        # duracion_carrera (iteración 3 del corpus).
        "variantes": [
            "que carreras tiene la upq", "que carreras ofrecen", "oferta educativa", "que ingenierias hay",
            "que licenciaturas tienen", "cuantas carreras hay en la upq", "que estudiar en la upq",
            "programas academicos de licenciatura", "opciones de ingenieria en la politecnica",
            "que carreras puedo estudiar", "cuales son las carreras", "dame la lista de ingenierias",
            "que programas educativos hay", "que puedo estudiar aqui", "carreras disponibles",
            "cuantas ingenierias tienen", "cuantas licenciaturas hay", "que opciones de carrera tienen",
            "oferta academica de la upq", "estoy indeciso que carreras hay", "todas las carreras de la politecnica",
            "que carreras de ingenieria tienen", "me interesa estudiar ingenieria que opciones hay",
            "nombres de las carreras", "catalogo de carreras",
        ],
    },
    # ------------------------------------------------------------------ #
    "posgrados": {
        "respuesta": (
            "**Posgrados (3 maestrías, 6 cuatrimestres)**\n"
            "1. **Maestría en Ingeniería Administrativa**\n"
            "2. **Maestría en Ingeniería en Sistemas Productivos y Tecnología Avanzada 4.0**\n"
            "3. **Maestría en Alta Dirección de las Organizaciones**\n\n"
            "- **Periodo de admisión:** del 1 de agosto hasta noviembre.\n"
            "- **Proceso de admisión:** 23.14 UMA (sujeto a actualización).\n"
            "- **Inscripción cuatrimestral:** público general 137.20 UMA · empresas con convenio 123.48 UMA · "
            "egresados 116.62 UMA · docentes y trabajadores UPQ 82.62 UMA.\n"
            "- Informes: Dirección de Investigación y Posgrado, ext. 330."
        ),
        "variantes": [
            "tienen maestrias", "que posgrados ofrece la upq", "cuanto cuesta la maestria", "hay maestria en la upq",
            "maestria en ingenieria administrativa", "maestria en industria 4.0", "maestria en alta direccion",
            "costo de inscripcion a la maestria", "cuando es la admision a posgrado", "cuanto dura la maestria",
            "requisitos para entrar a la maestria", "posgrados disponibles", "precio de la maestria para egresados",
            "tienen doctorado", "maestria en sistemas productivos", "que materias tiene la maestria en ingenieria administrativa",
            "quiero estudiar una maestria", "descuento en maestria para trabajadores de la upq",
            "cuanto cuesta el proceso de admision de maestria", "maestrias en linea o presenciales",
            "perfil de ingreso de la maestria", "opciones de posgrado", "estudios de posgrado en la politecnica",
            "la maestria tiene tesis", "cuantas maestrias hay",
        ],
    },
    # ------------------------------------------------------------------ #
    "admision_nuevo_ingreso": {
        "respuesta": (
            "**Admisión Modalidad Mixta (nuevo ingreso, enero–abril 2027)**\n"
            "- **Esquema:** clases sabatinas presenciales + actividades en plataforma digital entre semana.\n"
            "- **Carreras:** Comercio Internacional y Aduanas, Administración, Mecatrónica, Manufactura Avanzada y "
            "Tecnologías de la Información e Innovación Digital.\n"
            "- **Costo:** 15.93 UMA (no reembolsable).\n"
            "- **Pre-registro y documentos:** 5 oct – 4 nov 2026, en PDF individuales a `proceso.admisionmixta@upq.edu.mx` "
            "(comprobante de pago, certificado de bachillerato, identificación oficial y CURP para extranjeros).\n"
            "- **Curso introductorio:** 7, 14 y 21 nov 2026 · **Examen de conocimientos:** 23 nov · "
            "**Examen de habilidades del pensamiento:** 25 nov.\n"
            "- **Resultados:** 11 dic 2026 en https://www.upq.mx · **Inscripciones:** 1–6 ene 2027 · "
            "**Inicio:** 6 ene (plataforma) y 9 ene 2027 (presencial)."
        ),
        "variantes": [
            "como entro a la upq", "proceso de admision", "requisitos para entrar a la universidad",
            "cuanto cuesta el examen de admision", "cuando es el examen de admision", "fechas de admision",
            "como me inscribo de nuevo ingreso", "que documentos necesito para el pre registro",
            "cuando salen los resultados de admision", "convocatoria de nuevo ingreso", "que es la modalidad mixta",
            "hay clases sabatinas", "a que correo mando mis documentos de admision", "curso introductorio de admision",
            "examen de habilidades del pensamiento", "quiero estudiar en la upq que hago", "vengo del bachillerato como ingreso",
            "cuando son las inscripciones de nuevo ingreso", "puedo estudiar los sabados", "costo del proceso de admision mixta",
            "pre registro de aspirantes", "que carreras hay en modalidad mixta", "puedo cambiar de carrera despues de elegir",
            "como mando los documentos en pdf", "admision enero 2027",
        ],
    },
    # ------------------------------------------------------------------ #
    "equivalencia_revalidacion": {
        "respuesta": (
            "**Ingreso por Equivalencia, Revalidación o Transferencia (ene–abr 2027)**\n"
            "- **Presencial:** ingreso a 2.º, 5.º, 8.º y 10.º cuatrimestre en las 7 carreras.\n"
            "- **Mixta:** Comercio Internacional (2.º–5.º y 7.º), Mecatrónica (2.º–5.º y 8.º), Administración, "
            "TI e Innovación Digital y Manufactura Avanzada (2.º).\n"
            "- **Costo:** 10.89 UMA (sin reembolsos ni prórrogas).\n"
            "- **Pre-registro y documentos:** 9–17 nov 2026 hasta las 16:00 h (recibo de pago, certificado o kardex, "
            "acta de nacimiento y plan de estudios con contenido temático).\n"
            "- **Entrevista:** 19–20 nov · **Examen de habilidades:** 25 nov · **Resultados:** 11 dic 2026.\n"
            "- **Inicio de clases:** 7 ene 2027.\n"
            "- Importante: No se aceptan estudios con más de **5 años** de antigüedad; solo se revalidan materias con promedio ≥ **8.0**."
        ),
        "variantes": [
            "como me cambio de otra universidad a la upq", "revalidacion de materias", "equivalencia de estudios",
            "transferencia de otra escuela", "puedo revalidar materias de otra universidad", "cuanto cuesta la equivalencia",
            "requisitos para revalidar", "vengo de otra universidad puedo entrar a quinto cuatrimestre",
            "a que cuatrimestre puedo ingresar por equivalencia", "fechas de equivalencia", "que promedio necesito para revalidar",
            "cuantos años de antiguedad pueden tener mis estudios", "documentos para revalidacion",
            "me quiero transferir a la upq", "convocatoria de equivalencia y revalidacion", "entrevista de revalidacion",
            "ya estudie en otra universidad y quiero continuar en la upq", "kardex para equivalencia",
            "revalidan materias con 7", "cuando salen resultados de equivalencia", "cambio de universidad",
            "ingreso por transferencia", "puedo entrar a octavo cuatrimestre", "costo de revalidacion de estudios",
            "dejé la carrera en otra escuela, me revalidan",
        ],
    },
    # ------------------------------------------------------------------ #
    "movilidad_nacional": {
        "respuesta": (
            "**Movilidad Nacional Entrante (2027-1)** — para estudiantes de licenciatura de universidades nacionales.\n"
            "1. **Pre-registro:** 2–15 nov 2026 en https://sistemaintegral.upq.edu.mx/admisionesmovilidad.php\n"
            "2. **Recepción de documentos:** 16–27 nov 2026 (carta de postulación, kardex, comprobante de seguro facultativo "
            "y recibo de inscripción de la universidad de origen).\n"
            "3. **Carta de aceptación:** 30 nov – 11 dic 2026.\n"
            "4. **Inicio de cuatrimestre:** 7 ene 2027.\n"
            "- Se permiten hasta **3 ciclos** de movilidad (máx. **2 consecutivos**, ninguno en estadía).\n"
            "-  Para movilidad **internacional** existe el programa **CONTIGO, Becas Embajadores** del Estado de Querétaro."
        ),
        "variantes": [
            "movilidad nacional", "como hago movilidad", "intercambio con otra universidad", "movilidad estudiantil",
            "quiero hacer un intercambio en la upq", "requisitos para movilidad", "fechas de movilidad nacional",
            "cuantos cuatrimestres puedo hacer de movilidad", "portal de movilidad", "carta de aceptacion de movilidad",
            "soy de otra universidad y quiero estudiar un semestre en la upq", "documentos para movilidad",
            "movilidad internacional", "puedo irme de intercambio al extranjero", "programa contigo becas embajadores",
            "necesito seguro facultativo para movilidad", "cuando inicia la movilidad", "intercambio academico",
            "se puede hacer movilidad durante la estadia", "pre registro de movilidad", "estancia academica en otra universidad",
            "movilidad entrante 2027", "como solicito intercambio estudiantil", "becas para intercambio internacional",
            "cuantos ciclos de movilidad consecutivos",
        ],
    },
    # ------------------------------------------------------------------ #
    "becas": {
        "respuesta": (
            "**Becas institucionales UPQ (ene–abr 2027)** — solo **una beca por cuatrimestre**.\n"
            "1. **Beca por Proyecto:** $2,500 M.N. mensuales (7 ene – 23 abr 2027) por 20 h/semana en un área de la UPQ. "
            "Solicitud **17–30 nov 2026** en el SII. Promedio mínimo **8.0**.\n"
            "2. **Exención por Excelencia Académica:** descuento en reinscripción. Solicitud **17 nov – 11 dic 2026**. "
            "Promedio ≥ **9.5** y sin materias reprobadas.\n"
            "3. **Exención por Vulnerabilidad:** descuento en reinscripción. Solicitud **17 nov – 4 dic 2026**; "
            "puede requerir entrevista con Orientación Educativa.\n\n"
            "- **Resultados:** 17 dic 2026 por correo y redes sociales. Porcentaje en el SII a partir del 1 ene 2027.\n"
            "- Dudas: `becas.institucionales@upq.edu.mx` · Dirección de Servicios Estudiantiles."
        ),
        "variantes": [
            "que becas hay", "como solicito una beca", "becas de la upq", "requisitos para la beca",
            "cuanto paga la beca por proyecto", "beca por excelencia academica", "que promedio necesito para beca",
            "cuando salen los resultados de becas", "beca por vulnerabilidad", "puedo tener dos becas",
            "fechas para pedir beca", "exencion de pago", "descuento en la reinscripcion por promedio",
            "hay apoyo economico para estudiantes", "beca de 2500", "donde solicito la beca",
            "que areas participan en beca por proyecto", "tengo 9.6 de promedio puedo tener beca",
            "convocatoria de becas enero abril", "correo de becas institucionales", "cuantas horas trabajo con la beca por proyecto",
            "no tengo dinero para pagar la colegiatura hay ayuda", "becas para alumnos de bajos recursos",
            "cuando abre la convocatoria de becas", "reporte mensual de beca",
        ],
    },
    # ------------------------------------------------------------------ #
    "servicio_social": {
        "respuesta": (
            "**Servicio Social** — Dirección de Vinculación (Edificio Biblioteca, 1.er piso), 08:00–17:00 h · "
            "`vinculacion.academica@upq.edu.mx` · ext. 405.\n"
            "1. Da de alta tu proyecto en el **SII**.\n"
            "2. Descarga e imprime el **Formato de inscripción** y recaba firmas.\n"
            "3. Entrégalo en Vinculación y súbelo firmado al SII.\n"
            "4. Notifica por correo para la aprobación del proyecto.\n"
            "5. Recoge tu **carta de presentación** y entrégala en la dependencia.\n"
            "6. Sube cada **reporte bimestral** firmado al SII.\n"
            "7. Al terminar, pide la **carta de liberación**, entrégala en Vinculación y súbela al SII.\n"
            "8. Notifica por correo para que se marque como **liberado**."
        ),
        "variantes": [
            "como hago mi servicio social", "servicio social", "pasos para el servicio social",
            "donde entrego mi servicio social", "como libero mi servicio social", "carta de liberacion del servicio social",
            "reportes bimestrales del servicio social", "como doy de alta mi proyecto de servicio social",
            "formato de inscripcion del servicio social", "a que correo mando lo del servicio social",
            "donde esta la oficina de vinculacion", "horario de vinculacion academica", "carta de presentacion para servicio social",
            "tramite de servicio social", "cuando termino el servicio social que hago", "donde subo mis reportes de servicio",
            "requisitos para iniciar servicio social", "quien aprueba mi proyecto de servicio social",
            "procedimiento de servicio social upq", "ya acabe mi servicio como lo libero", "servicio social en el sii",
            "necesito hacer servicio social para titularme", "donde pido informes del servicio social",
            "como registro mi dependencia de servicio social", "dudas sobre servicio social",
        ],
    },
    # ------------------------------------------------------------------ #
    "estancias_estadias": {
        "respuesta": (
            "**Estancias y Estadías**\n"
            "1. Haz tu **pre-registro en el SII** (Estancia I, Estancia II o Estadía).\n"
            "2. Busca empresa en la Bolsa de Trabajo o regístrala en `www.upq.mx → SII → Registro de Empresas`, enviando "
            "comprobante de domicilio (≤ 2 meses) y constancia de situación fiscal a `vinculacion.productiva@upq.edu.mx`.\n"
            "3. Ya reinscrito/a, solicita tu **carta de presentación**.\n"
            "- Formatos: **F01** (registro de proyecto) y **F02** (evaluación firmada por la empresa); al final se sube "
            "carta de liberación y reporte final.\n"
            "- **Coordinadores:** Comercio Int. — `estancias.negocios@upq.edu.mx` · Administración — `gerardo.gonzalez@upq.edu.mx` · "
            "Datos e IA — `pamela.ibarra@upq.edu.mx` · TI — `lilia.jimenez@upq.edu.mx` · Mecatrónica — `arturo.hernandez@upq.mx` · "
            "Manufactura — `maylu.romero@upq.edu.mx` · Automotriz — `araceli.gonzalez@upq.edu.mx`."
        ),
        "variantes": [
            "como hago mi estadia", "que es la estadia", "pre registro de estancia", "como registro una empresa para estadia",
            "carta de presentacion para estadia", "quien es el coordinador de estadias de mecatronica",
            "formato f01", "formato f02 de evaluacion", "requisitos para la estancia", "estancia i y estancia ii",
            "donde busco empresa para mis practicas", "practicas profesionales", "como libero la estadia",
            "coordinador de estancias de datos e inteligencia artificial", "correo de estancias de negocios",
            "la empresa necesita constancia de situacion fiscal", "fechas de estadia", "registro de empresa en el sii",
            "asesor upq para estadia", "reporte final de estadia", "en que cuatrimestre es la estadia",
            "estadia en una institucion de gobierno", "quien coordina estadias de tecnologias de la informacion",
            "como inicio mis practicas en empresa", "encuesta de satisfaccion de estadia",
        ],
    },
    # ------------------------------------------------------------------ #
    "formacion_dual_bolsa_trabajo": {
        "respuesta": (
            "**Formación Dual y Bolsa de Trabajo**\n"
            "- **Requisitos del estudiante (Dual):** promedio > **8.0**, estatus regular, inglés **B1**, sin antecedentes "
            "disciplinarios, primer ciclo aprobado, evaluación de habilidades blandas, informe de tutor/a y disponibilidad de tiempo.\n"
            "- **Bolsa de Trabajo:** más de 2,000 oportunidades en https://www.upq.mx/bolsa-de-trabajo/\n"
            "- **Empresas:** se registran en la bolsa y envían comprobante de domicilio y constancia fiscal (≤ 2 meses); "
            "autorización en 2–3 días hábiles para publicar en https://sistemaintegral.upq.edu.mx/empresas.php\n"
            "- **Difusión semanal de vacantes** (lunes) con el formato \"Vacante UPQ\".\n"
            "- Contacto: Vinculación Productiva — `vinculacion.productiva@upq.edu.mx` · ext. 402."
        ),
        "variantes": [
            "que es la formacion dual", "requisitos para el programa dual", "bolsa de trabajo", "hay vacantes de empleo",
            "como busco trabajo con la upq", "como publico una vacante en la upq", "soy empresa y quiero contratar egresados",
            "registro de empresas en la bolsa de trabajo", "que nivel de ingles piden para dual", "programa de formacion dual",
            "ofertas de empleo para estudiantes", "como entro al modelo dual", "quien es el instructor empresarial",
            "cuanto tarda la autorizacion de una empresa en la bolsa", "difusion de vacantes", "empleos para egresados upq",
            "trabajo de medio tiempo para alumnos", "que promedio piden para dual", "vinculacion productiva",
            "talento universitario", "quiero reclutar practicantes de la upq", "pagina de bolsa de trabajo",
            "formato vacante upq", "estudiar y trabajar al mismo tiempo en empresa", "requisitos del instructor universitario dual",
        ],
    },
    # ------------------------------------------------------------------ #
    "titulacion": {
        "respuesta": (
            "**Titulación 2026**\n"
            "**TSU** — convocatoria 27 oct – 18 nov 2026 · Costo **22.00 UMA** (título electrónico ante DGP, certificado, actas).\n"
            "Requisitos: 100 % de asignaturas del 2.º ciclo, estadía liberada, sin adeudos, servicio social liberado "
            "(y certificaciones Industria 4.0 en Mecatrónica, Automotriz y Manufactura). Informes: `tramite.titulacion.tsu@upq.edu.mx`.\n\n"
            "**Licenciatura / Ingeniería** — convocatoria 12 oct – 6 nov 2026 (cupo limitado).\n"
            "- Requisitos: 100 % de créditos, servicio social liberado y encuesta de egresados en el SII.\n"
            "- Costos: trámite **25.00 UMA** + registro ante DGP **4.61 UMA**.\n"
            "- Entregas: 6 fotos infantil y 4 fotos título ovaladas (6×9 cm), blanco y negro, papel mate autoadherible, vestimenta formal.\n"
            "- La **cédula profesional** se tramita después ante la DGP (e.firma vigente y CURP).\n"
            "- Informes: `tramite.titulacion@upq.edu.mx` · ext. 356."
        ),
        "variantes": [
            "como me titulo", "requisitos de titulacion", "cuanto cuesta titularse", "titulacion de tsu",
            "titulacion de ingenieria", "cuando es la convocatoria de titulacion", "que fotos necesito para el titulo",
            "como deben ser las fotografias para titulacion", "como tramito mi cedula profesional", "titulo electronico",
            "registro ante la dgp", "cuanto cuesta el titulo de licenciatura", "que vestimenta para las fotos del titulo",
            "correo de titulacion", "necesito servicio social liberado para titularme", "encuesta de egresados para titulacion",
            "como agendo cita de titulacion", "donde entrego mis fotos de titulo", "ya termine la carrera como obtengo mi titulo",
            "costo de titulacion tsu", "tramite de titulo profesional", "certificado total de estudios",
            "fechas de titulacion licenciatura 2026", "toma de protesta", "credencial siempre upq de egresados",
        ],
    },
    # ------------------------------------------------------------------ #
    "contrasena_sii": {
        "respuesta": (
            "**Restablecer contraseña del SII (alumnos)**\n"
            "1. Entra a https://sistemaintegral.upq.edu.mx/alumnos.php/ y da clic en **\"¿Olvidaste tu contraseña?\"**.\n"
            "2. Escribe tu **correo institucional** (ej. `014001234@upq.edu.mx`) y envía. Si no llega en 5 minutos, revisa SPAM.\n"
            "3. Abre el correo de `sau@upq.mx` (asunto *\"UPQ: Recuperar Clave Alumno\"*), entra con tu matrícula y la "
            "contraseña temporal, y cámbiala por una nueva de **mínimo 8 caracteres alfanuméricos**.\n"
            "- Usuario = tu **matrícula**. La contraseña se renueva aproximadamente **cada mes**.\n"
            "- Recomendado: Google Chrome o Mozilla Firefox con JavaScript habilitado.\n"
            "- Soporte: `servicios.estudiantiles@upq.edu.mx` · exts. 353, 354 y 355 (soporte SII también en 903, 945, 947)."
        ),
        "variantes": [
            "olvide mi contraseña del sii", "como recupero mi contraseña", "no puedo entrar al sii", "restablecer contraseña",
            "cambiar contraseña del sistema integral", "no me llega el correo de recuperacion", "olvide mi clave de alumno",
            "como entro al sistema integral", "mi contraseña no funciona", "recuperar clave alumno",
            "se me olvido la contraseña del portal de alumnos", "cuantos caracteres debe tener la contraseña",
            "contraseña temporal del sii", "no recuerdo mi password", "bloquee mi cuenta del sii",
            "como reseteo mi contraseña", "acceso al sii alumnos", "problemas para iniciar sesion en el sii",
            "a quien le pido ayuda con el sii", "correo sau upq", "olvide mi contrasena", "perdi mi contraseña",
            "no puedo iniciar sesion", "como cambio mi clave de acceso", "soporte del sistema integral",
        ],
    },
    # ------------------------------------------------------------------ #
    "casilleros": {
        "respuesta": (
            "**Casilleros** — vigencia **cuatrimestral**.\n"
            "- **Costo:** 1.00 UMA (**$117.00**) por cuatrimestre (cuota de recuperación).\n"
            "- **Trámite:** entra al **SII → Pagos → Solicitar Servicio** → selecciona *Cuota de recuperación cuatrimestral de "
            "casillero* → realiza el pago y llena el formulario de registro."
        ),
        "variantes": [
            "como rento un casillero", "casilleros", "hay lockers en la upq", "como solicito un locker",
            "cuanto dura la renta del casillero", "como pago el casillero", "quiero un casillero",
            "donde pido un casillero", "tramite de casillero", "cuota de casillero", "renta de lockers",
            "los casilleros son por cuatrimestre", "tienen casilleros para alumnos", "como aparto un casillero",
            "pago de locker en el sii", "formulario de registro de casillero", "necesito donde guardar mis cosas",
            "uso de casilleros", "solicitar servicio de casillero", "como obtengo un locker", "casillero para guardar mochila",
            "como renuevo mi casillero", "costo del casillero", "locker upq", "hay guardarropa o casilleros",
        ],
    },
    # ------------------------------------------------------------------ #
    "centro_idiomas": {
        "respuesta": (
            "**Centro de Idiomas UPQ (Inglés y Alemán)**\n"
            "- **Modalidad:** presencial sabatina, 08:00–13:00 h, planta alta del Edificio A.\n"
            "- **Inscripciones:** 22 jun – 11 sep 2026 · **Inicio:** 12 sep 2026.\n"
            "- **Exámenes de colocación:** 15–16 jul y 19–20 ago 2026 (09:00 y 14:00 h).\n"
            "- **Costos por cuatrimestre:** comunidad estudiantil **$2,612** · público general **$3,266** · "
            "empresas con convenio / egresados / administrativos **$2,939** · en pareja **$6,205** (pago único, sin reembolsos).\n"
            "- Requisito: ser mayor de 15 años.\n"
            "- Contacto: `centro.idiomas@upq.edu.mx` · ext. 403 · WhatsApp 446 129 7911."
        ),
        "variantes": [
            "tienen cursos de ingles", "centro de idiomas", "cuanto cuesta el curso de ingles", "puedo aprender aleman en la upq",
            "horario del centro de idiomas", "examen de colocacion de ingles", "inscripciones al centro de idiomas",
            "clases de idiomas los sabados", "cursos de ingles para publico en general", "costo de ingles para estudiantes",
            "donde es el centro de idiomas", "whatsapp del centro de idiomas", "edad minima para cursos de idiomas",
            "clases de aleman", "precio del curso de idiomas para egresados", "curso de ingles en pareja",
            "facturas del centro de idiomas", "cuando inician los cursos de idiomas", "correo del centro de idiomas",
            "quiero certificar mi nivel de ingles", "dan clases de ingles externas", "idiomas upq", "cursos sabatinos de ingles",
            "reembolso del curso de idiomas", "aprender un idioma en la universidad",
        ],
    },
    # ------------------------------------------------------------------ #
    "talleres_cocurriculares": {
        # Respuesta = pregunta de seguimiento; el detalle (horarios) lo da dialogo.py
        "respuesta": PREGUNTA_TALLER,
        "variantes": [
            "que talleres hay", "talleres deportivos", "talleres culturales", "hay taller de futbol",
            "horario de basquetbol", "donde es el taller de ajedrez", "tienen taekwondo", "clases de yoga en la upq",
            "hay taller de fotografia", "taller de baile", "actividades extracurriculares", "talleres cocurriculares",
            "a que hora es voleibol", "hay coro en la universidad", "clases de piano", "taller de dibujo",
            "que deportes puedo practicar", "tochito flag", "taller de bateria", "folclore horarios",
            "hay clases de musica", "actividades culturales de la upq", "donde se juega futbol en la upq",
            "taller de jazz", "produccion musical",
        ],
    },
    # ------------------------------------------------------------------ #
    "transporte_escolar": {
        # Respuesta = pregunta de seguimiento; el detalle (paradas y horarios) lo da dialogo.py
        "respuesta": PREGUNTA_RUTA,
        "variantes": [
            "hay transporte escolar", "rutas del camion de la upq", "a que hora pasa el pollo", "transporte el pollo",
            "ruta de pedro escobedo", "horario del autobus escolar", "paradas de la ruta 1", "camion de bernardo quintana",
            "hay ruta por constituyentes", "a que hora llega el camion a la upq", "transporte universitario",
            "ruta pie de la cuesta", "ruta boulevard de las americas", "cuantas rutas de transporte hay",
            "donde tomo el camion para la universidad", "horario vespertino del transporte", "el camion pasa por av de la luz",
            "como llego en transporte publico de la upq", "hay autobus desde el centro de queretaro",
            "parada del pollo en plaza del sol", "camion escolar de la politecnica", "ruta 06", "horarios del pollo",
            "transporte gratuito para alumnos", "a que hora sale el pollo",
        ],
    },
    # ------------------------------------------------------------------ #
    # Clase de RECHAZO: preguntas ajenas a la UPQ. Enseña al modelo de forma
    # supervisada qué NO debe responder; complementa al umbral de confianza.
    "fuera_de_dominio": {
        "respuesta": (
            "Lo siento, solo puedo responder preguntas sobre la **Universidad Politécnica de Querétaro**. \n"
            "Prueba con temas como admisión, carreras, becas, calendario, titulación o transporte, "
            "o consulta https://www.upq.mx"
        ),
        "variantes": [
            "que es la inteligencia emocional", "quien es el mejor futbolista del mundo", "cuentame una historia de terror",
            "que es un agujero negro", "quien descubrio america", "donde compro ropa barata",
            "cual es la montaña mas alta del mundo", "cuanto es 15 por 3", "como hago una pizza", "que dia es mañana",
            "como cambio el aceite de mi carro", "dime un poema", "quien canta esa cancion", "que pelicula esta en el cine",
            "como invierto en la bolsa", "cual es el rio mas largo", "que opinas de la politica",
            "receta de enchiladas", "como se juega poker", "cuantos planetas hay en el sistema solar",
            "como curo una gripa", "quien gano la eleccion", "donde venden celulares", "que es la criptomoneda",
            "traduce hello al frances", "como estara el trafico", "cual es tu comida favorita",
            "quien invento el telefono", "dame consejos para ligar", "como hago tarea de fisica",
        ],
    },
}


# ---------------------------------------------------------------------- #
# SEGUNDA RONDA DE VARIANTES (iteración 2 del corpus)
# Tras el primer entrenamiento, el análisis de errores de validación cruzada
# mostró que muchas confusiones ocurrían porque una palabra clave aparecía en
# UNA sola variante (ej. "taekwondo", "dgp", "rectora"): si esa variante caía
# en el conjunto de prueba, el modelo nunca había visto la palabra. Estas
# variantes repiten el vocabulario clave de cada intención en frases nuevas.
# ---------------------------------------------------------------------- #
VARIANTES_EXTRA = {
    "saludo": [
        "hola buenas tardes tengo una duda", "buenos dias asistente", "hola que tal, me ayudas", "hey hola",
        "que onda bot", "hi hola", "hello buenas", "buen dia, necesito informacion", "saludos cordiales",
        "hola, que preguntas puedo hacerte", "que temas manejas", "con que me puedes ayudar",
        "hola soy alumno nuevo", "hola soy aspirante", "buenas tardes, quisiera informacion",
    ],
    "despedida": [
        "gracias, hasta luego", "adios gracias", "nos vemos luego", "hasta pronto bot", "chao gracias",
        "muchas gracias muy amable", "te agradezco mucho la ayuda", "listo gracias", "ok, ya quedo claro, gracias",
        "gracias que tengas buen dia", "bye gracias", "ya no tengo dudas, adios", "fue de gran ayuda, gracias",
        "perfecto, muchas gracias por todo", "excelente, nos vemos",
    ],
    "contacto_ubicacion": [
        "direccion de la upq", "como llego a la universidad", "telefono de la upq", "pagina de internet de la upq",
        "instagram de la upq", "facebook oficial de la universidad", "en que municipio queda la upq",
        "la universidad esta en el marques", "nombre de la rectora de la upq", "quien es la rectora de la universidad",
        "como me comunico con la upq por telefono", "numero de informes de la upq", "ubicacion de la universidad politecnica",
        "carretera estatal 420", "codigo postal de la universidad",
    ],
    "directorio_extensiones": [
        "extension de la carrera de mecatronica", "extension de la direccion de datos e inteligencia artificial",
        "extension de tecnologias de la informacion", "extension de administracion", "extension de comercio internacional",
        "extension de manufactura avanzada", "extension de servicios estudiantiles", "que extension es caja",
        "extension de cultura y deporte", "extension de la biblioteca", "extension de vinculacion academica",
        "extension del centro de idiomas", "extension de titulacion", "numero de extension de rectoria",
        "a que extension llamo para hablar con la direccion de carrera",
    ],
    "historia_identidad": [
        "historia de la upq", "cuantos años de historia tiene la universidad", "cuantos egresados hay",
        "mascota de la universidad", "polo y poli son cardenales", "por que la mascota es un ave roja",
        "mosquero cardenal pyrocephalus rubinus", "laboratorios de la upq", "laboratorio de vehiculos electricos",
        "fabrica de ideas de la upq", "programa stem women in upq", "mujeres en ingenieria upq",
        "acreditacion de las carreras de la upq", "infraestructura de la universidad", "cuentame la historia de la upq",
    ],
    "mision_vision_valores": [
        "mision de la upq", "vision de la upq", "vision 2030 de la universidad", "valores institucionales de la upq",
        "cuales son los valores de la universidad", "politica de calidad de la universidad",
        "objetivos de calidad de la upq", "filosofia de la universidad", "que quiere lograr la upq para 2030",
        "valor de igualdad", "valor de responsabilidad y respeto", "principios y valores de la upq",
        "mision institucional", "metas institucionales", "cual es la vision institucional de la upq",
    ],
    "calendario_escolar": [
        "inicio de clases enero 2027", "fin del cuatrimestre", "fechas de vacaciones", "vacaciones de semana santa",
        "calendario del cuatrimestre", "fechas de reinscripcion cuatrimestral", "fecha de baja temporal",
        "baja voluntaria fecha limite", "dias no laborables", "dias que no hay clases en noviembre",
        "fechas de evaluaciones parciales", "captura de calificaciones", "fecha de pago etc",
        "pago de recursamiento fecha", "alta de asignaturas fechas",
    ],
    "oferta_educativa": [
        "carreras de la upq", "que ingenierias ofrece la upq", "licenciaturas de la upq", "lista de carreras",
        "ingenierias y licenciaturas", "las 7 carreras", "que carreras estan acreditadas",
        "que licenciaturas ofrece la universidad", "oferta de carreras 2027", "carreras profesionales upq",
        "que carreras hay en modalidad presencial", "tipos de carreras", "carreras de la politecnica de queretaro",
        "en que me puedo inscribir", "que ingenierias y licenciaturas hay",
    ],
    "posgrados": [
        "maestrias de la upq", "posgrado en la upq", "costo de la maestria", "maestria en ingenieria administrativa costo",
        "maestria en sistemas productivos y tecnologia avanzada 4.0", "maestria en alta direccion de las organizaciones",
        "inscripcion a maestria en uma", "admision a la maestria", "cuantos cuatrimestres dura la maestria",
        "maestria para egresados de la upq", "optativas de la maestria", "proyecto de tesis de maestria",
        "maestria industria 4.0 requisitos", "cuanto cuesta el posgrado", "informes de posgrado",
    ],
    "admision_nuevo_ingreso": [
        "admision de nuevo ingreso", "examen de admision upq", "requisitos de admision", "como ingreso a la upq desde bachillerato",
        "resultados del examen de admision", "fecha del examen de conocimientos", "pre registro de admision",
        "correo proceso admision mixta", "costo de admision 15.93 uma", "documentos para admision",
        "curso introductorio obligatorio", "admision modalidad mixta sabatina", "inscripcion de nuevo ingreso enero",
        "certificado de bachillerato para admision", "quiero entrar a estudiar a la upq",
    ],
    "equivalencia_revalidacion": [
        "revalidacion de estudios", "equivalencia de materias", "transferencia a la upq", "revalidar materias de otra escuela",
        "costo de equivalencia 10.89 uma", "requisitos de equivalencia", "promedio minimo para revalidar materias",
        "antiguedad maxima de estudios para revalidar", "entrevista de equivalencia", "kardex para revalidacion",
        "plan de estudios para revalidacion", "vengo de otra universidad", "cambiarme de universidad a la upq",
        "ingreso a quinto cuatrimestre por revalidacion", "resultados de revalidacion",
    ],
    "movilidad_nacional": [
        "movilidad nacional entrante", "intercambio estudiantil nacional", "requisitos de movilidad",
        "carta de postulacion de movilidad", "fechas de movilidad", "pre registro movilidad", "portal de movilidad upq",
        "intercambio internacional", "becas embajadores contigo", "movilidad al extranjero", "cuantos ciclos de movilidad",
        "seguro facultativo movilidad", "carta de aceptacion movilidad", "estudiar un cuatrimestre en la upq siendo de otra universidad",
        "hacer intercambio",
    ],
    "becas": [
        "becas institucionales", "beca por proyecto", "beca de excelencia academica", "beca de vulnerabilidad",
        "solicitar beca en el sii", "resultados de becas", "requisitos de beca", "promedio para beca",
        "cuanto dan de beca", "exencion de pago por excelencia", "exencion de pago por vulnerabilidad",
        "puedo tener mas de una beca", "apoyo economico de la upq", "fechas de solicitud de becas", "beca upq",
    ],
    "servicio_social": [
        "servicio social upq", "alta del servicio social", "liberacion del servicio social", "reporte bimestral",
        "carta de liberacion servicio social", "formato de inscripcion servicio social", "correo de vinculacion academica",
        "oficina de vinculacion", "proyecto de servicio social", "donde hago el servicio social",
        "pasos del servicio social", "carta de presentacion del servicio social", "subir reportes al sii",
        "terminar servicio social", "informes servicio social",
    ],
    "estancias_estadias": [
        "estadia", "estancias", "estadias en empresa", "pre registro de estadia", "registro de empresa para estancia",
        "carta de presentacion estadia", "coordinador de estadias", "coordinadora de estancias de tecnologias de la informacion",
        "coordinador de estancias de mecatronica", "formato f01 estadia", "formato f02 empresa", "liberacion de estadia",
        "practicas profesionales en empresa", "reporte final estadia", "asesor de estadia",
    ],
    "formacion_dual_bolsa_trabajo": [
        "formacion dual", "modelo dual", "programa dual requisitos", "bolsa de trabajo upq", "vacantes de trabajo",
        "publicar vacante", "empresa quiere publicar vacante en la upq", "ofertas de trabajo para alumnos",
        "empleo para egresados", "nivel de ingles b1 para dual", "registro en la bolsa de trabajo",
        "vinculacion productiva correo", "instructor empresarial dual", "instructor universitario dual", "buscar empleo",
    ],
    "titulacion": [
        "titulacion", "titularme", "tramite de titulacion", "titulo profesional", "titulo de licenciatura",
        "titulo de tsu", "costo del titulo", "fotos para titulo", "fotografias tamaño infantil para titulo",
        "cedula profesional", "registro del titulo ante la dgp", "convocatoria de titulacion 2026",
        "requisitos para titularme", "cita de titulacion", "correo tramite titulacion",
    ],
    "contrasena_sii": [
        "contraseña del sii", "recuperar contraseña del sii", "olvide la contraseña del sistema integral",
        "restablecer clave del sii", "no puedo entrar al sistema integral", "cambiar mi contraseña",
        "olvide mi contraseña", "recuperar mi clave", "no me deja iniciar sesion en el sii", "contraseña sii alumnos",
        "correo para recuperar contraseña", "olvidaste tu contraseña sii", "acceso al sistema integral de alumnos",
        "clave de acceso al sii", "soporte de contraseña",
    ],
    "casilleros": [
        "casillero", "locker", "lockers", "rentar casillero", "pagar casillero", "casillero cuatrimestral",
        "solicitar casillero en el sii", "pago de casillero", "registro de casillero", "casilleros para estudiantes",
        "apartar locker", "renta de casillero", "cuota de recuperacion de casillero", "como pido un casillero",
        "quiero rentar un locker",
    ],
    "centro_idiomas": [
        "centro de idiomas upq", "curso de ingles", "curso de aleman", "clases de ingles", "ingles sabatino",
        "costo del curso de ingles", "examen de colocacion", "inscripcion centro de idiomas", "horario de ingles sabatino",
        "cursos de idiomas", "ingles para publico en general", "precio de idiomas para estudiantes",
        "contacto del centro de idiomas", "aprender ingles en la upq", "aprender aleman",
    ],
    "talleres_cocurriculares": [
        "taller de futbol", "taller de basquetbol", "taller de voleibol", "taller de ajedrez", "taller de taekwondo",
        "taller de yoga", "taller de piano", "taller de coro", "taller de folclore", "taller de fotografia",
        "taller de tochito flag", "horario de talleres deportivos", "horario de talleres culturales",
        "talleres de deporte y cultura", "taller de baile de salon",
    ],
    "transporte_escolar": [
        "transporte escolar", "el pollo", "camion el pollo", "rutas del pollo", "horario del camion escolar",
        "ruta 01 avenida de la luz", "ruta 02 pedro escobedo", "ruta 03 paseo constituyentes",
        "ruta 04 bernardo quintana", "ruta 05 pie de la cuesta", "ruta 06 boulevard de las americas",
        "paradas del transporte escolar", "a que hora sale el camion", "camion para llegar a la upq",
        "rutas de transporte",
    ],
    "fuera_de_dominio": [
        "quien es el presidente de estados unidos", "que es la gravedad", "cuentame algo gracioso", "que hora es en japon",
        "receta de galletas", "quien gano el partido de ayer", "como esta el clima en monterrey", "recomiendame una serie",
        "cuanto cuesta el dolar hoy", "que es el bitcoin", "donde compro boletos para un concierto", "como bajo de peso rapido",
        "cual es la capital de alemania", "como instalo un programa", "que signo zodiacal soy",
    ],
}
# ---------------------------------------------------------------------- #
# ITERACIÓN 3: intenciones nuevas
#   - una intención por carrera (misión, visión, perfiles y mapa curricular)
#   - duración y estructura de las carreras
#   - mapa del campus / ubicación de edificios
#   - servicios de biblioteca y préstamo de material deportivo
# ---------------------------------------------------------------------- #
INGLES = "Inglés I–VIII (uno por cuatrimestre)"

NUEVAS_INTENCIONES = {
    "carrera_mecatronica": {
        "respuesta": (
            "**Ingeniería en Mecatrónica (IM)** — 10 cuatrimestres · TSU en **Automatización** (6.º) · "
            "Ingeniería Mecatrónica (10.º)\n\n"
            "- **Objetivo:** crear, innovar y aplicar conocimientos en la automatización de procesos productivos, "
            "mediante la sinergia de la ingeniería mecánica, el control inteligente y la electrónica.\n"
            "- **Misión:** formar profesionales capaces de diseñar, desarrollar e integrar sistemas mecatrónicos, "
            "combinando mecánica, electrónica, control y automatización, con un modelo basado en competencias.\n"
            "- **Visión:** ser una carrera reconocida a nivel regional, nacional e internacional por el liderazgo y la "
            "capacidad innovadora de sus egresados.\n"
            "- **Perfil de ingreso:** Matemáticas, Física y Habilidades digitales.\n"
            "- **Perfil de egreso:** supervisar sistemas automatizados, desarrollar soluciones de automatización, diseñar "
            "sistemas mecatrónicos, usar Inteligencia Artificial e IoT, e integrar y programar robots industriales.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Procesos Industriales, Metodología de la Programación, Metrología\n"
            "- **2.º** Cálculo Diferencial, Física, Probabilidad y Estadística, Circuitos Eléctricos, Dibujo para Ingeniería\n"
            "- **3.º** Cálculo Integral, Elementos Mecánicos, Electrónica Digital, Electrónica Analógica y de Potencia\n"
            "- **4.º** Cálculo de Varias Variables, Materiales, Control de Motores Eléctricos, Sistemas Neumáticos e Hidráulicos, Instrumentación Industrial\n"
            "- **5.º** Ecuaciones Diferenciales, Controladores Lógicos Programables (PLC), Procesos de Manufactura, Sistemas Automáticos\n"
            "- **6.º** Estadía (TSU en Automatización)\n"
            "- **7.º** Modelado y Simulación, Cinemática y Dinámica de Robots, Instrumentación Virtual, Sistemas Embebidos\n"
            "- **8.º** Diseño Asistido por Computadora, Ingeniería de Control, Programación de Robots Industriales, CAM/CNC, Diseño de Sistemas Mecatrónicos\n"
            "- **9.º** Sistemas Eléctricos Industriales, Control Avanzado, Administración de Mantenimiento, Manufactura Flexible\n"
            "- **10.º** Estadía (Ingeniería Mecatrónica)\n\n"
            "Dirección de carrera: ext. 311"
        ),
        "variantes": [
            "que se ve en mecatronica", "materias de mecatronica", "mapa curricular de ingenieria mecatronica",
            "plan de estudios de mecatronica", "hay carrera de mecatronica", "ingenieria mecatronica",
            "mision de la carrera de mecatronica", "vision de mecatronica", "perfil de egreso de mecatronica",
            "perfil de ingreso de mecatronica", "que hace un ingeniero mecatronico", "en mecatronica ven robots",
            "que materias llevo en primer cuatrimestre de mecatronica", "mecatronica tiene programacion de plc",
            "que tsu dan en mecatronica", "tsu en automatizacion", "de que trata la carrera de mecatronica",
            "quiero estudiar mecatronica", "informacion de la carrera de mecatronica", "objetivo de la carrera de mecatronica",
            "en que cuatrimestre se ve control en mecatronica", "mecatronica lleva mucha electronica",
            "que necesito saber para entrar a mecatronica", "carrera de robotica", "materias de noveno de mecatronica",
            "mecatronica ve sistemas embebidos", "temario de mecatronica", "ingenieria en mecatronica upq",
            "en mecatronica se ve inteligencia artificial", "mecatronica que aprendo", "IM upq",
            "asignaturas de la ingenieria mecatronica", "mecatronica cnc y robots industriales",
            "que estudia un mecatronico", "carrera de automatizacion y robotica", "dame info de mecatronica",
            "cuales son las materias de la carrera de mecatronica", "mecatronica perfil", "como es la carrera de mecatronica",
            "mecatronica mision y vision",
        ],
    },
    "carrera_itiid": {
        "respuesta": (
            "**Ingeniería en Tecnologías de la Información e Innovación Digital (ITIID)** — 10 cuatrimestres · "
            "TSU en **Desarrollo de Software Multiplataforma** (6.º)\n\n"
            "- **Objetivo:** formar profesionales capaces de desarrollar soluciones integrales basadas en tecnologías de "
            "vanguardia que optimicen los procesos y recursos del sector productivo.\n"
            "- **Misión:** formación integral basada en competencias, pensamiento crítico, responsabilidad social, inclusión "
            "y uso responsable de las tecnologías de la información.\n"
            "- **Visión:** contribuir al desarrollo tecnológico regional y nacional por la excelencia y responsabilidad "
            "profesional de sus egresados.\n"
            "- **Perfil de ingreso:** manejo de dispositivos digitales, Lógica y Álgebra.\n"
            "- **Perfil de egreso:** proponer, desarrollar e implementar soluciones integrales con herramientas de "
            "vanguardia tecnológica para resolver problemáticas complejas.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Fundamentos de Redes, Física, Fundamentos de Programación\n"
            "- **2.º** Cálculo Diferencial, Conmutación y Enrutamiento de Redes, Probabilidad y Estadística, Programación Estructurada, Sistemas Operativos\n"
            "- **3.º** Cálculo Integral, Calidad para el Diseño de Software, Bases de Datos, Programación Orientada a Objetos\n"
            "- **4.º** Cálculo de Varias Variables, Aplicaciones Web, Estructura de Datos, Aplicaciones Móviles, Análisis y Diseño de Software\n"
            "- **5.º** Ecuaciones Diferenciales, Web Orientada a Servicios, Bases de Datos Avanzadas, Estándares y Métricas de Software\n"
            "- **6.º** Estadía (TSU en Desarrollo de Software Multiplataforma)\n"
            "- **7.º** Formulación de Proyectos de Tecnología, Fundamentos de Inteligencia Artificial, Ética y Legislación en TI, Seguridad Informática, Optativa I\n"
            "- **8.º** Electrónica Digital, Gestión de Proyectos, Programación para IA, Administración de Servidores, Informática Forense, Optativa II\n"
            "- **9.º** Internet de las Cosas, Evaluación de Proyectos, Ciencia de Datos, Tecnologías Disruptivas, Optativa III\n"
            "- **10.º** Estadía (Ingeniería en TI e Innovación Digital)\n\n"
            "Dirección de carrera: ext. 337"
        ),
        "variantes": [
            "que se ve en tecnologias de la informacion", "materias de itiid", "mapa curricular de itiid",
            "plan de estudios de tecnologias de la informacion e innovacion digital", "tienen carrera de sistemas o software",
            "ingenieria en tecnologias de la informacion e innovacion digital", "perfil de egreso de ingenieria en tecnologias de la informacion",
            "mision de itiid", "vision de la carrera de tecnologias de la informacion", "perfil de ingreso de itiid",
            "tsu en desarrollo de software multiplataforma", "carrera de programacion", "quiero ser programador que carrera estudio",
            "hay carrera de desarrollo de software", "itiid que materias tiene", "en itiid se ve ciberseguridad",
            "informatica forense en que carrera", "carrera de redes y programacion", "aplicaciones moviles y web en que carrera",
            "ingenieria en sistemas computacionales", "que hace un ingeniero en tecnologias de la informacion",
            "temario de ti e innovacion digital", "informacion de la carrera de itiid", "itiid upq",
            "en itiid se ve inteligencia artificial", "materias de bases de datos en itiid", "carrera de computacion",
            "de que trata innovacion digital", "objetivo de la carrera de tecnologias de la informacion",
            "asignaturas de itiid", "dame info de tecnologias de la informacion", "como es la carrera de itiid",
            "itiid mision y vision", "carrera de software upq", "que aprendo en tecnologias de la informacion",
            "itiid optativas", "en que cuatrimestre se ve programacion orientada a objetos", "ingenieria en tic",
            "carrera de informatica", "tecnologias de la informacion perfil",
        ],
    },
    "carrera_automotriz": {
        "respuesta": (
            "**Ingeniería en Tecnología Automotriz (ITA)** — 10 cuatrimestres · TSU en **Tecnología Automotriz** (6.º)\n\n"
            "- **Objetivo:** formar profesionistas competentes para desarrollar sistemas y componentes automotrices de "
            "acuerdo al mercado, así como desarrollar, implementar y validar tecnología en sistemas automotrices.\n"
            "- **Misión:** formar profesionistas en tecnología automotriz con pensamiento crítico, conciencia ciudadana, "
            "liderazgo y vocación de servicio, capaces de generar, aplicar y difundir el conocimiento.\n"
            "- **Visión:** ser la principal opción de los ingenieros en tecnología automotriz por su liderazgo y desarrollo tecnológico.\n"
            "- **Perfil de ingreso:** Matemáticas, Física, Ofimática básica y Programación básica; pasión por los automóviles.\n"
            "- **Perfil de egreso:** diseñar, analizar e impulsar el desarrollo tecnológico de productos, sistemas y "
            "componentes de la industria automotriz, y validar nuevos sistemas.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Álgebra Lineal, Fundamentos de Química, Sistemas Hidroneumáticos\n"
            "- **2.º** Probabilidad y Estadística, Física, Tecnología de Materiales, Electrónica Analógica, Metrología y Normalización\n"
            "- **3.º** Cálculo Diferencial, Dibujo para Ingeniería, Manufactura Asistida por Computadora, Electrónica Digital\n"
            "- **4.º** Cálculo Integral, Dibujo Asistido por Computadora, Mecánica de Materiales, Automatización Automotriz, Seguridad e Higiene\n"
            "- **5.º** Cálculo de Varias Variables, Fundamentos de Programación, Ecuaciones Diferenciales, Sistemas Mecánicos Automotrices\n"
            "- **6.º** Estadía (TSU en Tecnología Automotriz)\n"
            "- **7.º** Sistemas Termodinámicos, Sistemas de Producción Automotriz, Gestión de la Calidad Automotriz, Vibraciones\n"
            "- **8.º** Innovación Automotriz, Mecánica de Fluidos, Planeación y Control de la Producción, Elementos de Máquinas, Autotrónica\n"
            "- **9.º** Administración de Proyectos, Transferencia de Calor, Ingeniería Asistida por Computadora, Propulsión Automotriz, Transmisión de Potencia\n"
            "- **10.º** Estadía (Ingeniería en Tecnología Automotriz)\n\n"
            "Dirección de carrera: ext. 341"
        ),
        "variantes": [
            "que se ve en automotriz", "materias de tecnologia automotriz", "mapa curricular de ingenieria automotriz",
            "plan de estudios de tecnologia automotriz", "tienen ingenieria automotriz", "ingenieria en tecnologia automotriz",
            "mision de la carrera automotriz", "vision de tecnologia automotriz", "perfil de egreso de automotriz",
            "perfil de ingreso de automotriz", "tsu en tecnologia automotriz", "carrera de coches", "carrera de autos",
            "me gustan los carros que carrera estudio", "que hace un ingeniero automotriz", "en automotriz se ve autotronica",
            "en que carrera se ve propulsion automotriz", "temario de ingenieria automotriz", "informacion de la carrera automotriz",
            "ita upq", "objetivo de la carrera de tecnologia automotriz", "asignaturas de automotriz",
            "dame info de automotriz", "como es la carrera de tecnologia automotriz", "automotriz mision y vision",
            "que aprendo en ingenieria automotriz", "automotriz lleva termodinamica", "carrera de diseño de vehiculos",
            "en que cuatrimestre se ve mecanica de fluidos en automotriz", "materias de quinto de automotriz",
            "ingenieria automotriz perfil", "quiero trabajar en la industria automotriz que estudio",
            "carrera relacionada con motores", "automotriz que materias lleva", "ingenieria de autos",
            "la carrera automotriz ve programacion", "automotriz sistemas de transmision", "carrera de mecanica automotriz",
            "de que trata tecnologia automotriz", "informacion de ita",
        ],
    },
    "carrera_idia": {
        "respuesta": (
            "**Ingeniería en Datos e Inteligencia Artificial (IDIA)** — 10 cuatrimestres · TSU en **Ciencia de Datos** (6.º)\n\n"
            "- **Objetivo:** formar profesionistas orientados a la recopilación, almacenamiento, procesamiento en tiempo "
            "real y visualización de información con herramientas de IA y Ciencia de Datos para la toma de decisiones.\n"
            "- **Misión:** formar profesionales capaces de manejar herramientas de inteligencia artificial y ciencia de "
            "datos, vinculados al sector productivo mediante la investigación y la innovación.\n"
            "- **Visión:** ser una carrera reconocida regional y nacionalmente por su excelencia profesional y la "
            "trascendencia de sus egresados.\n"
            "- **Perfil de ingreso:** Programación, ofimática básica, Estadística, Lógica matemática y Álgebra.\n"
            "- **Perfil de egreso:** procesar datos masivos en tiempo real, crear modelos predictivos, de clasificación o "
            "segmentación, gestionar algoritmos de IA y visualizar información con IA, IoT y Ciencia de Datos.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Física, Fundamentos de Algoritmos, Introducción a la Ingeniería de Datos\n"
            "- **2.º** Cálculo Diferencial, Programación, Probabilidad y Estadística, Matemáticas Discretas, Arquitectura de Computadoras y Servidores\n"
            "- **3.º** Cálculo Integral, Estructura de Datos, Procesamiento de Datos, Modelos Estadísticos\n"
            "- **4.º** Cálculo de Varias Variables, Herramientas de Visualización, Administración de Bases de Datos, Manejo Masivo de Datos, Centros de Datos\n"
            "- **5.º** Ecuaciones Diferenciales, Seguridad en Bases de Datos, Minería de Datos, Protección de la Información\n"
            "- **6.º** Estadía (TSU en Ciencia de Datos)\n"
            "- **7.º** Cómputo en la Nube, Inteligencia Artificial I, Internet de las Cosas, Cómputo de Alto Rendimiento, Ingeniería de Software\n"
            "- **8.º** Análisis de Redes Sociales, Ciberseguridad en la Nube, Inteligencia Artificial II, Ingeniería de Requerimientos, Sistemas Predictivos, Economía Digital\n"
            "- **9.º** Tendencias en Ciencia de Datos, Inteligencia de Negocios, Aplicaciones de IA, Modelado de Información Visual, Gestión de Proyectos\n"
            "- **10.º** Estadía (Ingeniería en Datos e IA)\n\n"
            "Dirección de carrera: ext. 336"
        ),
        "variantes": [
            "que se ve en datos e inteligencia artificial", "materias de idia", "mapa curricular de idia",
            "plan de estudios de ingenieria en datos e inteligencia artificial", "tienen ingenieria en inteligencia artificial",
            "ingenieria en datos e inteligencia artificial", "que materias lleva datos e inteligencia artificial",
            "tienen carrera de datos", "mision de idia", "vision de la carrera de datos e ia", "perfil de egreso de idia",
            "perfil de ingreso de datos e inteligencia artificial", "tsu en ciencia de datos", "carrera de ciencia de datos",
            "carrera de inteligencia artificial", "quiero estudiar ia", "que hace un ingeniero en datos",
            "en idia se ve machine learning", "mineria de datos en que carrera", "temario de datos e inteligencia artificial",
            "informacion de la carrera de idia", "idia upq", "objetivo de la carrera de datos e ia",
            "asignaturas de idia", "dame info de inteligencia artificial", "como es la carrera de datos",
            "idia mision y vision", "que aprendo en datos e inteligencia artificial", "carrera de big data",
            "en que cuatrimestre se ve inteligencia artificial i", "computo en la nube en que carrera",
            "idia perfil", "carrera de analisis de datos", "ingenieria en ia", "datos e ia que materias tiene",
            "carrera de ciencia de datos upq", "idia lleva estadistica", "carrera para trabajar con datos",
            "materias de septimo de idia", "de que trata datos e inteligencia artificial",
        ],
    },
    "carrera_manufactura": {
        "respuesta": (
            "**Ingeniería en Manufactura Avanzada (IMA)** *(antes Ingeniería en Tecnologías de Manufactura)* — "
            "10 cuatrimestres · TSU en **Procesos de Fabricación** (6.º)\n\n"
            "- **Objetivo:** atender las necesidades de los procesos de transformación de productos manufacturados mediante "
            "la gestión de sistemas de manufactura, métodos de producción y proyectos tecnológicos.\n"
            "- **Misión:** formar personas íntegras con enfoque en competencias que impulsen la competitividad global del "
            "sector manufacturero, con alta vinculación con el sector productivo.\n"
            "- **Visión:** ser la mejor opción educativa en ingeniería de manufactura en la región.\n"
            "- **Perfil de ingreso:** Aritmética, Geometría y Trigonometría; capacidad de observación y abstracción.\n"
            "- **Perfil de egreso:** diseñar productos enfocados a los procesos de fabricación, gestionar sistemas de "
            "manufactura y de calidad, y planificar y mejorar métodos de producción.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Seguridad, Higiene y Medio Ambiente, Química Básica, Metrología\n"
            "- **2.º** Cálculo Diferencial, Física, Estudio del Trabajo, Costos de Producción, Probabilidad y Estadística\n"
            "- **3.º** Cálculo Integral, Dibujo Industrial, Procesos de Fabricación I, Control de Calidad\n"
            "- **4.º** Cálculo de Varias Variables, Dibujo para Ingeniería, Procesos de Fabricación II, Mantenimiento Industrial, Fundamentos de Mecánica\n"
            "- **5.º** Ecuaciones Diferenciales, Manufactura Asistida por Computadora, Dimensiones y Tolerancias Geométricas, Electricidad y Electrónica Industrial\n"
            "- **6.º** Estadía (TSU en Procesos de Fabricación)\n"
            "- **7.º** Simulación de Procesos de Manufactura, Lean Six Sigma, Diseño del Producto, Neumática e Hidráulica, Lógica Digital\n"
            "- **8.º** Sistemas Avanzados de la Calidad, Sistemas de Producción, Mecánica de Materiales, Manufactura Aditiva, PLC y Redes Industriales\n"
            "- **9.º** Administración Financiera, Manufactura Flexible, Innovaciones de Manufactura, Ingeniería de Plásticos, Investigación de Operaciones\n"
            "- **10.º** Estadía (Ingeniería en Manufactura Avanzada)\n\n"
            "Dirección de carrera: ext. 319"
        ),
        "variantes": [
            "que se ve en manufactura avanzada", "materias de manufactura avanzada", "mapa curricular de manufactura",
            "plan de estudios de ingenieria en manufactura avanzada", "que es manufactura avanzada",
            "ingenieria en manufactura avanzada", "mision de manufactura avanzada", "vision de la carrera de manufactura",
            "perfil de egreso de manufactura", "perfil de ingreso de manufactura avanzada", "tsu en procesos de fabricacion",
            "ingenieria en tecnologias de manufactura", "carrera de procesos de fabricacion", "que hace un ingeniero en manufactura",
            "en manufactura se ve lean six sigma", "manufactura aditiva en que carrera", "temario de manufactura avanzada",
            "informacion de la carrera de manufactura", "ima upq", "objetivo de la carrera de manufactura avanzada",
            "asignaturas de manufactura", "dame info de manufactura avanzada", "como es la carrera de manufactura",
            "manufactura mision y vision", "que aprendo en manufactura avanzada", "carrera de ingenieria industrial",
            "carrera de produccion y calidad", "en que cuatrimestre se ve control de calidad en manufactura",
            "manufactura perfil", "manufactura avanzada que materias lleva", "carrera de fabricacion de productos",
            "manufactura lleva impresion 3d", "ingenieria de plasticos en que carrera", "materias de octavo de manufactura",
            "de que trata manufactura avanzada", "quiero estudiar manufactura", "manufactura ve plc",
            "carrera para trabajar en fabricas", "ingenieria de procesos industriales", "informacion de ima",
        ],
    },
    "carrera_administracion": {
        "respuesta": (
            "**Licenciatura en Administración (LA)** — 10 cuatrimestres · TSU en **Gestión del Capital Humano** (6.º)\n\n"
            "- **Objetivo:** formar profesionistas con sólida base humanista y ética, capaces de planear, organizar, "
            "integrar, dirigir y controlar organizaciones.\n"
            "- **Misión:** formar administradores responsables con alto nivel académico, sólidas habilidades analíticas "
            "y gerenciales, y altos valores profesionales.\n"
            "- **Visión:** ser una carrera reconocida nacional e internacionalmente por el desempeño de sus egresados "
            "(TSU y licenciatura) y su compromiso social.\n"
            "- **Perfil de ingreso:** Matemáticas, Economía, Derecho e Historia; inclinación por el emprendimiento.\n"
            "- **Perfil de egreso:** resolver problemas y tomar decisiones con base científica y matemática, comunicarse "
            "en inglés (A1–A2) y dirigir con liderazgo, ética y habilidades gerenciales.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Gestión del Capital Humano, Fundamentos de Administración, Marco Legal de las Organizaciones\n"
            "- **2.º** Contabilidad I, Desarrollo del Capital Humano, Planeación Estratégica, Microeconomía, Derecho Corporativo\n"
            "- **3.º** Probabilidad y Estadística, Contabilidad II, Fundamentos de Calidad, Macroeconomía\n"
            "- **4.º** Fundamentos de Mercadotecnia, Análisis Financiero, Comportamiento Organizacional, Sueldos y Salarios I, Legislación Laboral\n"
            "- **5.º** Integración del Capital Humano, Seguridad e Higiene Laboral, Desarrollo Organizacional, Sueldos y Salarios II\n"
            "- **6.º** Estadía (TSU en Gestión del Capital Humano)\n"
            "- **7.º** Mercadotecnia Estratégica, Tecnologías Aplicadas a los Negocios, Modelos de Negocios, Evaluación del Desempeño, Gestión de la Calidad\n"
            "- **8.º** Dirección Estratégica, Investigación de Operaciones, Sistemas de Información, Emprendimiento Social, Administración de la Producción\n"
            "- **9.º** Comercio y Logística Internacional, Consultoría Empresarial, Propiedad Intelectual, Innovación Sostenible, Talento Humano, Finanzas Corporativas\n"
            "- **10.º** Estadía (Licenciatura en Administración)\n\n"
            "Dirección de carrera: ext. 322"
        ),
        "variantes": [
            "que se ve en administracion", "materias de administracion", "mapa curricular de administracion",
            "plan de estudios de la licenciatura en administracion", "hay licenciatura en administracion",
            "licenciatura en administracion", "mision de administracion", "vision de la carrera de administracion",
            "perfil de egreso de administracion", "perfil de ingreso de administracion", "tsu en gestion del capital humano",
            "carrera de recursos humanos", "que hace un licenciado en administracion", "en administracion se ve contabilidad",
            "en que carrera se ve sueldos y salarios", "temario de administracion", "informacion de la licenciatura en administracion",
            "objetivo de la licenciatura en administracion", "asignaturas de administracion", "dame info de administracion",
            "como es la carrera de administracion", "administracion mision y vision", "que aprendo en administracion",
            "carrera de administracion de empresas", "administracion de pymes", "en que cuatrimestre se ve mercadotecnia",
            "administracion perfil", "administracion que materias lleva", "carrera de negocios y empresas",
            "administracion lleva matematicas", "capital humano en que carrera", "materias de cuarto de administracion",
            "de que trata la licenciatura en administracion", "quiero estudiar administracion", "carrera de gestion empresarial",
            "administracion finanzas corporativas", "licenciatura para emprendedores", "lic en administracion upq",
            "carrera de administracion y gestion", "en administracion se ve derecho",
        ],
    },
    "carrera_comercio": {
        "respuesta": (
            "**Licenciatura en Comercio Internacional y Aduanas (LCIA)** — 10 cuatrimestres · TSU en "
            "**Procesos Logísticos** (6.º)\n\n"
            "- **Objetivo:** formar profesionales capaces de dirigir, asesorar y ejecutar estrategias gerenciales y de "
            "negociación internacional, y de administrar procesos de exportación, importación, operaciones aduaneras y logística.\n"
            "- **Misión:** formar líderes en Comercio Internacional y Aduanas con preparación ética y multidisciplinaria, "
            "capaces de dirigir estrategias innovadoras en entornos globales.\n"
            "- **Visión:** ser un programa líder nacional e internacional en la formación de profesionales en comercio "
            "internacional y aduanas.\n"
            "- **Perfil de ingreso:** Administración, Aritmética, Economía y Estadística.\n"
            "- **Perfil de egreso:** dirigir y ejecutar estrategias administrativas, financieras y de mercadotecnia en "
            "entornos multiculturales, como líder ético y transformacional.\n\n"
            "**Mapa curricular** (además de " + INGLES + "):\n"
            "- **1.º** Fundamentos Matemáticos, Negocios Internacionales, Introducción a la Logística, Normatividad del Comercio Internacional\n"
            "- **2.º** Probabilidad y Estadística, Mercadotecnia, Economía, Sistema Armonizado y Merceología, Fundamentos de Administración\n"
            "- **3.º** Contabilidad, Legislación Aplicada a los Negocios, Geografía Económica Internacional, Clasificación Arancelaria I\n"
            "- **4.º** Contabilidad de Costos, Administración de la Producción, Infraestructura Logística, Comercialización Estratégica, Investigación de Mercados Internacionales\n"
            "- **5.º** Finanzas Corporativas, Gestión de la Calidad, Cadena de Suministro, Financiamiento y Formas de Pago Internacional\n"
            "- **6.º** Estadía (TSU en Procesos Logísticos)\n"
            "- **7.º** Derecho Internacional, Comercio Sostenible, Investigación de Operaciones, Logística Internacional, Envase y Embalaje\n"
            "- **8.º** Pedimentos y Legislación Aduanera I, Tratados Comerciales Internacionales, Protocolo de Negocios, Evaluación de Proyectos, Ecosistemas Digitales\n"
            "- **9.º** Pedimentos y Legislación Aduanera II, Plan de Negocios de Exportación, Negociación Internacional, Trámites Aduanales, Consultoría\n"
            "- **10.º** Estadía (Licenciatura en Comercio Internacional y Aduanas)\n\n"
            "Dirección de carrera: ext. 324"
        ),
        "variantes": [
            "que se ve en comercio internacional", "materias de comercio internacional y aduanas", "mapa curricular de comercio internacional",
            "plan de estudios de comercio internacional y aduanas", "tienen comercio internacional",
            "licenciatura en comercio internacional y aduanas", "mision de comercio internacional", "vision de la carrera de aduanas",
            "perfil de egreso de comercio internacional", "perfil de ingreso de comercio internacional", "tsu en procesos logisticos",
            "carrera de logistica", "carrera de aduanas", "que hace un licenciado en comercio internacional",
            "en comercio internacional se ve pedimentos", "clasificacion arancelaria en que carrera", "temario de comercio internacional",
            "informacion de la carrera de comercio internacional", "lcia upq", "objetivo de comercio internacional y aduanas",
            "asignaturas de comercio internacional", "dame info de comercio internacional", "como es la carrera de aduanas",
            "comercio internacional mision y vision", "que aprendo en comercio internacional", "carrera de negocios internacionales",
            "importaciones y exportaciones que carrera", "en que cuatrimestre se ve logistica internacional",
            "comercio internacional perfil", "comercio internacional que materias lleva", "carrera de comercio exterior",
            "aduanas lleva tratados comerciales", "cadena de suministro en que carrera", "materias de octavo de comercio internacional",
            "de que trata comercio internacional y aduanas", "quiero estudiar comercio internacional",
            "carrera para trabajar en una aduana", "comercio internacional se ve derecho internacional", "informacion de lcia",
            "licenciatura en negocios internacionales",
        ],
    },
    "duracion_carrera": {
        "respuesta": (
            "**Duración de las carreras** — todas las ingenierías y licenciaturas duran lo mismo: **10 cuatrimestres**, "
            "aproximadamente **3 años y 4 meses** (se cursan 3 cuatrimestres por año: sep–dic, ene–abr y may–ago).\n\n"
            "- **1.º – 3.º cuatrimestre:** primer ciclo de formación (≈ 1,575 h).\n"
            "- **4.º – 5.º cuatrimestre** y **6.º: Estadía** en empresa → título de **Técnico Superior Universitario (TSU)**.\n"
            "- **7.º – 9.º cuatrimestre:** tercer ciclo de formación.\n"
            "- **10.º cuatrimestre: Estadía** en empresa → título de **Licenciatura / Ingeniería**.\n\n"
            "Es decir, a mitad de la carrera ya obtienes un título de TSU. Las **maestrías** duran **6 cuatrimestres**."
        ),
        "variantes": [
            "cuanto dura la carrera", "cuantos cuatrimestres son", "cuantos cuatrimestres dura una ingenieria",
            "cuantos años dura la carrera", "que titulo intermedio dan", "que es el tsu", "que es el tecnico superior universitario",
            "que titulo obtengo al sexto cuatrimestre", "titulo de tsu en la carrera", "duracion de las ingenierias",
            "todas las carreras duran lo mismo", "en cuanto tiempo termino la licenciatura", "cuanto tiempo dura una carrera en la upq",
            "cuanto dura el tsu en la upq", "cuantos semestres son", "la carrera es por semestres o cuatrimestres",
            "cuantos cuatrimestres tiene un año", "cuando obtengo el tsu", "duracion de la licenciatura",
            "en cuantos años me titulo", "cuantos ciclos de formacion hay", "cuantos cuatrimestres dura una licenciatura",
            "son 3 años de carrera", "cuanto se tarda en terminar ingenieria", "cuanto dura la maestria vs la carrera",
            "a la mitad de la carrera me dan titulo", "en que cuatrimestre me dan el tsu", "dan dos titulos",
            "estructura de la carrera", "cuanto tiempo dura estudiar en la upq", "tiempo de duracion de la carrera",
            "a los cuantos cuatrimestres soy tsu", "despues del tsu cuantos cuatrimestres faltan",
            "es mas corta la carrera que en otras universidades", "cuatrimestres totales", "10 cuatrimestres",
            "cuanto dura el tsu", "duracion del tecnico superior", "cuanto falta para terminar si voy en quinto",
            "cuanto dura un cuatrimestre",
        ],
    },
    "mapa_campus": {
        "respuesta": (
            "**Mapa del campus UPQ**\n"
            "- **Edificios académicos y laboratorios:** Edificio **A**, Edificio **B**, Edificio **C**, **CIDEA**, "
            "**CAPTA**, **LT1** y el **Edificio de Talleres Cocurriculares (TCC)**.\n"
            "- **Servicios y recreación:** **Biblioteca**, Cafetería Principal, Cafetería cerca del Edificio A / canchas, "
            "Canchas de Usos Múltiples 1 y 2, cancha de fútbol soccer y canchas deportivas externas.\n"
            "- **Accesos:** Caseta 1 (entrada/salida), Caseta 2 (entrada) y zonas de estacionamiento.\n\n"
            "**Qué hay en cada edificio:**\n"
            "- **Edificio A:** aulas; Centro de Idiomas en la planta alta.\n"
            "- **Edificios B y C:** salas isópticas y salones de cómputo; el **C** tiene el laboratorio de redes.\n"
            "- **CIDEA y CAPTA:** talleres de la carrera de Tecnología Automotriz.\n"
            "- **LT1:** sala 3D, Salón de Artes Visuales y laboratorios de Manufactura.\n"
            "- **Biblioteca:** en el primer piso está la Dirección de Vinculación.\n\n"
            "**Códigos de salón:** LT1, A, B, C, D (Biblioteca), CI (CIDEA) o CA (CAPTA) + guion + planta "
            "(1 = baja, 2 = alta) + número de salón. Ejemplo: **B-102** = Edificio B, planta baja, salón 02.\n\n"
            "Tu horario en el **SII** indica el edificio y salón de cada materia."
        ),
        "variantes": [
            "donde esta el salon b-102", "busca el salon c-205", "en que edificio esta el lt1-110", "donde queda el aula a-201",
            "donde esta el laboratorio de redes", "donde estan los salones de computo", "donde esta la sala 3d",
            "donde estan los talleres de automotriz", "donde estan los laboratorios de manufactura", "como leo el codigo de mi salon",
            "donde estan los salones", "donde esta el edificio a", "mapa del campus", "edificios de la upq",
            "donde queda el edificio c", "donde esta la cafeteria", "donde estan las canchas", "como encuentro mi salon",
            "en que edificio son las clases", "que es el cidea", "donde esta capta", "donde esta el lt1",
            "donde estan los talleres cocurriculares", "croquis de la universidad", "donde esta el estacionamiento",
            "por que caseta entro", "donde esta la sala isoptica", "en que edificio esta el centro de idiomas",
            "donde esta la oficina de servicios estudiantiles", "cuantos edificios hay", "distribucion del campus",
            "donde esta el edificio b", "soy nuevo y no se donde esta mi salon", "donde estan las aulas",
            "planta alta del edificio a", "ubicacion de los edificios", "como me muevo dentro del campus",
            "donde esta la cancha de futbol", "donde estan los laboratorios", "que hay en el campus",
            "donde esta la caseta 1", "salones de clase", "mapa de la upq", "en que edificio esta mi carrera",
            "donde esta el salon de artes visuales", "plano de la universidad", "donde se encuentra la cafeteria principal",
            "edificio de talleres", "como llego al edificio cidea", "donde estan las canchas de usos multiples",
        ],
    },
    "biblioteca": {
        "respuesta": (
            "**Servicios de Biblioteca** — Edificio Biblioteca · ext. 361\n"
            "- **Salas:** puedes apartar/rentar una sala **firmando y anotando tu matrícula** en el registro.\n"
            "- **Computadoras:** con el mismo proceso (firma + matrícula) puedes usar una computadora.\n"
            "- **Libros:** también con firma + matrícula puedes solicitar libros del acervo.\n"
            "- **Horario:** la biblioteca cierra a las **7:00 p.m.**\n"
            "- **Multa:** 0.19 UMA por cada día de retraso en la entrega de material bibliográfico.\n\n"
            "Ten a la mano tu **matrícula** cuando vayas a pedir cualquier servicio."
        ),
        "variantes": [
            "como rento una sala de la biblioteca", "biblioteca", "servicios de la biblioteca", "como pido un libro",
            "prestamo de libros", "puedo usar una computadora en la biblioteca", "prestan computadoras",
            "como aparto un cubiculo para estudiar", "sala de estudio en la biblioteca", "donde esta la biblioteca",
            "que necesito para pedir un libro", "rentar sala para trabajar en equipo", "la biblioteca presta laptops",
            "como saco un libro de la biblioteca", "uso de computadoras de la biblioteca", "necesito mi matricula para la biblioteca",
            "prestamo de salas", "donde puedo estudiar en la upq", "hay computadoras para alumnos",
            "quiero reservar una sala", "requisitos para usar la biblioteca", "como uso el acervo de la biblioteca",
            "puedo llevarme un libro", "tengo que firmar para usar la computadora", "salas de la biblioteca para equipo",
            "donde imprimo o uso compu", "biblioteca prestamo", "pedir libros prestados", "rentar computadora",
            "apartar sala biblioteca", "libros de la carrera en la biblioteca", "como pido una sala",
            "hay salas para estudiar en grupo", "computadoras disponibles en la universidad", "servicio de biblioteca upq",
            "acervo bibliografico", "busco un libro de calculo", "la biblioteca pide credencial o matricula",
            "consultar libros", "espacio para hacer tarea",
        ],
    },
    "horarios_atencion": {
        "respuesta": (
            "**Horarios de atención**\n"
            "- **Oficinas de servicios** (Servicios Estudiantiles, Vinculación, etc.): cierran a las **5:00 p.m.** "
            "(Vinculación atiende de 8:00 a.m. a 5:00 p.m.).\n"
            "- **Biblioteca:** cierra a las **7:00 p.m.**\n\n"
            "Si vas a hacer un trámite, llega con tiempo antes del cierre. Conmutador: (442) 101 9000."
        ),
        "variantes": [
            "a que hora cierra servicios estudiantiles", "a que hora cierra la biblioteca", "horario de la biblioteca",
            "horario de atencion de las oficinas", "hasta que hora atienden en servicios escolares",
            "a que hora cierran las oficinas", "horario de servicios estudiantiles", "la biblioteca abre en la tarde",
            "hasta que hora esta abierta la biblioteca", "a que hora cierra vinculacion", "horario de oficinas de la upq",
            "puedo ir a hacer un tramite a las 6", "a que hora puedo ir a servicios estudiantiles",
            "la biblioteca cierra a las 7", "las oficinas cierran a las 5", "hasta que hora puedo estudiar en la biblioteca",
            "horarios de atencion", "a que hora salen los de servicios estudiantiles", "a que hora abre y cierra vinculacion",
            "atienden despues de las 5", "a que hora cierra la oficina de servicios", "horario para hacer tramites",
            "si llego a las 6 sigue abierta la biblioteca", "horario de cierre de la biblioteca",
            "cual es el horario de las oficinas administrativas", "hasta que hora puedo pedir un libro",
            "a que hora cierran", "horario de atencion a alumnos", "oficinas abiertas en la tarde",
            "hasta cuando atienden", "la biblioteca esta abierta en la noche", "horario de servicios escolares",
            "a que hora termina la atencion en ventanilla", "a que hora puedo entregar documentos",
            "horario de oficina", "cierran a las cinco", "biblioteca hasta las 7", "que horario tiene la biblioteca",
            "horario del area de servicios", "hasta que hora abren las oficinas de servicios",
        ],
    },
    "prestamo_material_deportivo": {
        "respuesta": (
            "**Préstamo de balones** — en **Servicios Estudiantiles** puedes pedir prestado un balón de "
            "**fútbol soccer, voleibol, básquetbol o fútbol americano**.\n"
            "- **Requisito:** dejar tu **credencial de estudiante** mientras lo usas; te la regresan al devolver el balón.\n"
            "- Servicios Estudiantiles: exts. 352, 353 y 354.\n\n"
            "Si buscas entrenar en equipo, revisa también los **talleres deportivos** (fútbol, básquetbol, voleibol, tochito flag…)."
        ),
        "variantes": [
            "me prestan un balon", "como rento un balon de futbol", "prestamo de balones", "donde pido una pelota",
            "prestan balon de basquetbol", "quiero un balon de voleibol", "balon de futbol americano",
            "prestan material deportivo", "como pido una pelota para jugar", "rentar pelota de futbol",
            "que necesito para que me presten un balon", "dejo mi credencial por el balon", "servicios estudiantiles presta balones",
            "donde consigo un balon para jugar en la cancha", "prestamo de pelotas", "hay balones para alumnos",
            "pedir balon de basket", "rentan balones de volley", "quiero jugar futbol donde pido balon",
            "pelota de americano prestamo", "balon prestado", "como saco un balon", "me prestan una pelota de basquet",
            "prestamo deportivo", "material para jugar en la upq", "renta de balones", "balones de voleibol prestamo",
            "necesito un balon para la cancha", "piden credencial para el balon", "donde rentan pelotas",
            "prestan balones en servicios estudiantiles", "quiero jugar basquet y no tengo balon",
            "como consigo un balon de futbol soccer", "articulos deportivos prestamo", "pelota de futbol",
            "balon de futbol", "pelota de voleibol", "pelota de basquetbol", "tienen balones de tochito",
            "prestamo de equipo deportivo",
        ],
    },
}

INTENCIONES.update(NUEVAS_INTENCIONES)

# ---------------------------------------------------------------------- #
# ITERACIÓN 4: identidad del asistente (Pol-IA), equipos representativos y
# la guía de costos / manual del SII (datos/guia_costos_y_manual_sii_upq.md)
# ---------------------------------------------------------------------- #
NUEVAS_INTENCIONES_4 = {
    "sobre_polia": {
        "respuesta": (
            "Me llamo **Pol-IA**, el asistente virtual de la UPQ.\n\n"
            "Mi nombre está inspirado en **Poli**, una de las mascotas de la universidad (los cardenales **Polo y Poli**), "
            "combinado con **IA** de *inteligencia artificial*.\n\n"
            "Funciono con un modelo de aprendizaje supervisado (TF-IDF + SVM) que se ejecuta localmente y clasifica tu "
            "pregunta para darte la información oficial de la UPQ."
        ),
        "variantes": [
            "como te llamas", "cual es tu nombre", "quien eres", "hola quien eres", "de donde viene tu nombre",
            "por que te llamas polia", "que significa polia", "quien es polia", "eres un robot", "eres una ia",
            "que tipo de bot eres", "tienes nombre", "como se llama el asistente", "polia que significa",
            "por que ese nombre", "quien te creo", "como funcionas", "eres inteligencia artificial",
            "tu nombre tiene que ver con la mascota", "polia viene de poli", "presentate", "dime tu nombre",
            "que quiere decir tu nombre", "eres chatgpt", "con que modelo funcionas", "como te pusieron ese nombre",
            "eres una persona real", "estoy hablando con un bot", "que tipo de asistente eres", "polia",
            "eres el chatbot de la upq", "origen de tu nombre", "significado de polia", "eres poli",
            "por que tu nombre tiene ia", "como sabes las respuestas", "de donde sacas la informacion",
            "eres humano", "nombre del chatbot", "que es polia",
            "por que te llamas pol-ia", "que significa pol-ia", "quien es pol-ia", "de donde sale el nombre pol-ia",
            "pol ia que significa",
        ],
    },
    "equipos_representativos": {
        "respuesta": (
            "**Equipos representativos de la UPQ**\n"
            "- **Deportivos:** Básquetbol, Fútbol femenil, Fútbol varonil, Voleibol, Béisbol varonil y Flag (tochito).\n"
            "- **Cívicos y artísticos:** Banda de guerra, Escolta, Banda de rock, Rondalla y Canto.\n"
            "- **Académicos y otros:** Oratoria, Debate y E-sports.\n\n"
            "Si formas parte de un equipo representativo, en el SII (*Seguimiento Cuatrimestral > Carga Académica Actual*) "
            "aparece como tu **Taller Cocurricular**. Para informes, acude a Cultura y Deporte (ext. 372)."
        ),
        "variantes": [
            "equipos representativos", "que equipos representativos hay", "hay equipo de futbol", "equipo de futbol femenil",
            "futbol varonil representativo", "hay equipo de basquetbol", "equipo de voleibol de la upq", "hay equipo de beisbol",
            "beisbol varonil", "equipo de flag", "equipo de tochito representativo", "banda de guerra", "escolta de la upq",
            "hay banda de rock", "rondalla", "grupo de canto", "equipo de oratoria", "club de debate", "equipo de debate",
            "e-sports", "hay equipo de esports", "videojuegos competitivos en la upq", "como entro a un equipo representativo",
            "quiero representar a la universidad", "selecciones deportivas de la upq", "representativos culturales",
            "hay equipo femenil", "la upq compite en torneos", "como me uno a la escolta", "quiero entrar a la banda de guerra",
            "concursos de oratoria", "equipo representativo de basquet", "hay seleccion de futbol", "grupos representativos",
            "representativo de voleibol", "equipo de beisbol de la universidad", "quiero tocar en la banda de rock",
            "pruebas para el equipo de futbol", "el representativo cuenta como taller", "representativos de la politecnica",
        ],
    },
    "costos_inscripcion": {
        "respuesta": (
            "**Cuotas de licenciatura** (tarifas en UMA diario, vigentes hasta nueva actualización)\n"
            "- **Proceso de admisión:** 15.93 UMA\n"
            "- **Inscripción nuevo ingreso:** 45.00 UMA (trabajadores UPQ o sus hijos: 38.51)\n"
            "  - En partes: 2 pagos bimestrales de 22.50 · 4 pagos mensuales de 11.25 · 5 pagos de 9.00\n"
            "- **Reinscripción cuatrimestral:** 45.00 UMA (trabajadores UPQ o sus hijos: 38.51)\n"
            "  - En partes: 2 pagos bimestrales de 24.67 · 4 pagos mensuales de 12.33 · 5 pagos de 9.87\n"
            "  - **Reinscripción temprana** (apoyo a la economía de los estudiantes): 42.00 UMA\n"
            "  - **Reinscripción extemporánea:** 49.35 UMA (trabajadores UPQ o sus hijos: 42.20)\n"
            "- **Recursamiento de asignatura:** 10.89 UMA · **Curso especial:** 13.61 · "
            "**Evaluación a título de competencia:** 17.70\n"
            "- **Equivalencia, revalidación o transferencia:** 10.89 UMA · **Inscripción practicante:** 5.92\n\n"
            "Los pagos se generan en el **SII > Pagos**. Las cuotas de posgrado son distintas (pregúntame por la maestría)."
        ),
        "variantes": [
            "cuanto cuesta la inscripcion", "cuanto cuesta la reinscripcion", "costo de la colegiatura", "cuanto pago por cuatrimestre",
            "precio de la reinscripcion", "cuanto cuesta estudiar en la upq", "puedo pagar la reinscripcion en partes",
            "reinscripcion en pagos mensuales", "cuanto cuesta la reinscripcion extemporanea", "cuanto cuesta el recursamiento",
            "costo de recursar una materia", "cuanto cuesta un curso especial", "evaluacion a titulo de competencia costo",
            "reinscripcion temprana", "descuento para hijos de trabajadores upq", "cuanto es la inscripcion de nuevo ingreso",
            "cuantas uma es la reinscripcion", "pagar en 5 pagos", "pago bimestral de reinscripcion", "cuanto cuesta un cuatrimestre",
            "es cara la upq", "costos de la universidad", "cuotas de licenciatura", "tabulador de cuotas",
            "catalogo de cuotas", "cuanto cuesta ser alumno de la upq", "precio por cuatrimestre", "colegiatura upq",
            "si me reinscribo tarde cuanto pago", "pago de inscripcion en mensualidades", "cuanto cuesta la inscripcion de practicante",
            "costo de reinscripcion para trabajadores", "es gratis la universidad", "cuanto se paga al semestre",
            "monto de la reinscripcion", "cuanto pago si repruebo una materia", "costo del curso especial de licenciatura",
            "tarifas de inscripcion", "cuotas en uma", "cuanto cuesta inscribirme",
            "inscripcion 45 uma", "reinscripcion 45 uma", "cuanto cuesta reinscribirme tarde", "pago de reinscripcion en 4 mensualidades",
            "cuanto pago de colegiatura cada cuatrimestre",
        ],
    },
    "costos_documentos": {
        "respuesta": (
            "**Costos de documentos y servicios**\n"
            "- **Constancia de estudios:** 0.83 UMA · **Constancia de créditos aprobados:** 0.83 UMA\n"
            "- **Historial académico, boleta de calificaciones o kárdex:** 1.10 UMA cada uno\n"
            "- **Certificado de estudios parcial:** 7.10 UMA ($833.00) · **Duplicado de certificado final:** 7.10 UMA\n"
            "- **Duplicado de constancia de servicio social:** 1.17 UMA\n"
            "- **Emisión de título:** Licenciatura 12.26 UMA ($2,933.00) · TSU $2,581.00 · Posgrado 24.50 UMA ($3,736.00) · "
            "Título electrónico 4.61 UMA ($541.00)\n"
            "- **Reposición de credencial (TAG) estudiante / transporte:** 1.77 UMA (**$208.00**)\n"
            "- **Fotocopias e impresiones:** 100 copias 0.83 UMA ($97.00) · 200 copias 1.45 UMA ($170.00)\n"
            "- **Casillero cuatrimestral:** 1.00 UMA ($117.00) · **Multa biblioteca:** 0.19 UMA por día de retraso\n"
            "- **Inglés:** evaluación de reubicación de nivel o curso intensivo, 10.89 UMA ($1,278.00) · "
            "Cursos complementarios $2,112.00\n"
            "- **Práctica remedial:** 0.61 UMA ($72.00)\n\n"
            "Se solicitan en **SII > Pagos > Solicitar Servicio**."
        ),
        "variantes": [
            "cuanto cuesta una constancia de estudios", "como pido una constancia", "costo del kardex", "cuanto cuesta el kardex",
            "precio de la boleta de calificaciones", "cuanto cuesta el historial academico", "costo del certificado parcial",
            "perdi mi credencial cuanto cuesta reponerla", "reposicion de credencial", "reposicion del tag de transporte",
            "cuanto cuestan las copias", "costo de impresiones", "duplicado de certificado", "constancia de creditos aprobados",
            "duplicado de constancia de servicio social", "cuanto cuesta el curso intensivo de ingles",
            "examen de reubicacion de ingles costo", "cuanto es la multa de la biblioteca", "me atrase en entregar un libro",
            "cuanto cuesta la emision del titulo", "costo de cursos complementarios", "practica remedial costo",
            "necesito una constancia para el seguro", "tramitar constancia de estudios", "cuanto cuesta un documento oficial",
            "costos de tramites escolares", "precio de constancias", "credencial nueva costo", "se me perdio el tag",
            "costo de fotocopias", "cuanto pago por una boleta", "certificado de estudios cuanto cuesta",
            "precio del duplicado del certificado", "cuanto cuesta imprimir en la upq", "costo de la credencial de transporte",
            "documentos que puedo solicitar", "cuanto cuesta la constancia", "costo de servicios escolares",
            "precios de documentos", "constancia 0.83 uma", "cuanto cuesta reponer la credencial", "precio de 100 copias",
            "costo de un duplicado", "cuanto cuesta pedir mi historial academico impreso",
        ],
    },
    "certificacion_industria40": {
        "respuesta": (
            "**Certificación y Plataforma Industria 4.0**\n"
            "- **Certificación Industria 4.0:** cuatrimestral 6.20 UMA ($727.00) · en 2 pagos bimestrales de 3.47 UMA ($407.00) · "
            "en 4 pagos mensuales de 1.74 UMA ($204.00) · total 31.01 UMA ($3,638.00)\n"
            "- **Plataforma Industria 4.0:** mismas tarifas (cuatrimestral $727.00, total $3,638.00)\n\n"
            "Las certificaciones en Industria 4.0 son requisito para la titulación de TSU en **Mecatrónica, Tecnología "
            "Automotriz y Manufactura Avanzada**."
        ),
        "variantes": [
            "certificacion industria 4.0", "cuanto cuesta la certificacion industria 4.0", "plataforma industria 4.0",
            "que es la certificacion 4.0", "costo de la plataforma industria 4.0", "pagar certificacion en mensualidades",
            "certificacion 4.0 es obligatoria", "certificaciones para titularme de mecatronica", "precio total de la certificacion",
            "certificacion industria 4.0 cuatrimestral", "industria 4.0 pago bimestral", "cuanto pago por la plataforma 4.0",
            "certificacion para automotriz", "certificacion para manufactura avanzada", "por que me cobran industria 4.0",
            "cobro de industria 4.0", "que carreras necesitan certificacion 4.0", "costo total industria 4.0",
            "certificacion 4.0 en 4 pagos", "plataforma 4.0 cuanto cuesta", "industria 4.0 727 pesos",
            "certificaciones industria cuatro punto cero", "requisito de certificacion para tsu", "certificado industria 4.0",
            "pago de plataforma industria", "certificacion tecnologica", "cuanto cuesta certificarse", "uma de la certificacion 4.0",
            "certificacion industria 40", "cobro de plataforma", "mensualidad de la certificacion", "certificacion obligatoria mecatronica",
            "precio certificacion industria", "industria 4.0 total 3638", "como pago la certificacion 4.0",
            "certificacion 4.0 manufactura", "certificacion 4.0 automotriz", "plataforma industria 4.0 bimestral",
            "que incluye la plataforma 4.0", "certificacion de competencias 4.0",
        ],
    },
    "servicios_laboratorio": {
        "respuesta": (
            "**Servicios de laboratorio y pruebas técnicas** (cada servicio cobra preparación de muestra + prueba + reporte)\n"
            "- **Espectrofotometría VIS:** preparación $12 · medida $88 · reporte $18\n"
            "- **Intemperismo acelerado en cámara de arco de xenón:** preparación $282 · prueba $82 · reporte $13,989\n"
            "- **Intemperismo en cámara de temperatura y humedad:** preparación $282 · prueba $50 · reporte $9,344\n"
            "- **Intemperismo en cámara de radiación UV:** preparación $282 · prueba $50 · reporte $9,344\n"
            "- **Intemperismo en cámara de temperatura controlada con/sin radiación IR:** preparación $282 · prueba $106 · reporte $9,344\n"
            "- **Calorimetría diferencial de barrido (DSC):** preparación $170 · medida $1,275 · reporte $255\n"
            "- **Análisis termogravimétrico (TGA):** preparación $170 · medida $1,275 · reporte $255\n"
            "- **Impacto en caída libre:** preparación $12 · prueba $88 · reporte $18\n"
            "- **Microscopía de alta resolución:** preparación $117 · prueba $878 · reporte $176"
        ),
        "variantes": [
            "servicios de laboratorio", "pruebas de laboratorio para empresas", "cuanto cuesta una prueba de laboratorio",
            "espectrofotometria", "camara de arco de xenon", "intemperismo acelerado", "calorimetria diferencial de barrido",
            "analisis termogravimetrico", "prueba tga", "prueba dsc", "microscopia de alta resolucion", "prueba de impacto en caida libre",
            "camara de radiacion uv", "camara de temperatura y humedad", "la upq hace pruebas tecnicas", "renta de laboratorios",
            "costos de pruebas de materiales", "analisis de materiales en la upq", "puedo mandar muestras a analizar",
            "precio de microscopia", "laboratorio de pruebas", "ensayos de laboratorio", "reporte de resultados de laboratorio",
            "servicios tecnologicos a empresas", "cuanto cuesta el reporte de intemperismo", "pruebas de envejecimiento acelerado",
            "laboratorio de caracterizacion", "medicion de espectrofotometria vis", "pruebas con radiacion infrarroja",
            "cuanto cobran por analizar una muestra", "preparacion de muestras", "servicios de laboratorio externos",
            "pruebas termicas de materiales", "tienen microscopio de alta resolucion", "pruebas de resistencia al impacto",
            "cotizacion de pruebas de laboratorio", "laboratorio para tesis", "pruebas de degradacion por uv",
            "calorimetria precio", "termogravimetria costo",
        ],
    },
    "seguro_facultativo": {
        "respuesta": (
            "**Seguro Facultativo (IMSS)** — servicio médico **gratuito** del IMSS para estudiantes inscritos que **no** "
            "tengan otra protección médica (por padres, cónyuge o trabajo).\n\n"
            "**Paso 1. Verifica tu vigencia:** entra a https://serviciosdigitales.imss.gob.mx/gestionAsegurados-web-externo/vigencia "
            "con tu **NSS**, **CURP** y correo personal, y descarga la **Constancia de Vigencia**. Si marca *inconsistencias en "
            "datos*, acude a la subdelegación del IMSS.\n\n"
            "**Paso 2. Según tu caso:**\n"
            "- **Ya estoy asegurado por la UPQ:** envía la constancia a `seguro.facultativo@upq.edu.mx` y tramita tu carnet "
            "en la clínica del IMSS más cercana a tu domicilio.\n"
            "- **No estoy asegurado:** acude a la ventanilla de **Servicios Estudiantiles** con tu constancia para el alta.\n"
            "- **Estoy asegurado por otra institución, trabajo, padres o cónyuge:** si quieres el seguro de la UPQ, primero "
            "tramita la **baja de la afiliación anterior**, saca una nueva constancia y acude a Servicios Estudiantiles. Si "
            "prefieres conservar tu seguro actual, debes ir a Servicios Estudiantiles a **firmar el formato de renuncia**."
        ),
        "variantes": [
            "seguro facultativo", "como tramito el seguro facultativo", "tengo seguro medico como estudiante", "seguro del imss para estudiantes",
            "como me doy de alta en el imss", "constancia de vigencia imss", "nss para el seguro", "como saco mi numero de seguridad social",
            "la upq me da seguro medico", "seguro gratuito imss", "ya tengo seguro por mis papas", "renuncia al seguro facultativo",
            "como cambio mi seguro de otra escuela a la upq", "baja del seguro de mi escuela anterior", "correo de seguro facultativo",
            "carnet del imss", "clinica del imss que me toca", "inconsistencias en datos imss", "estoy asegurado por mi trabajo",
            "vigencia de derechos imss", "servicio medico para alumnos", "seguro medico universitario", "alta en el seguro facultativo",
            "sefa upq", "tengo derecho al seguro del imss", "si me enfermo tengo seguro", "seguro de gastos medicos de la escuela",
            "como verifico si estoy asegurado", "constancia de vigencia de derechos", "tramite del imss",
            "me asegura la universidad", "seguro social estudiantes", "darme de alta en el imss como estudiante",
            "ya tengo imss por mi esposo", "formato de renuncia al seguro", "como uso el seguro facultativo",
            "seguro facultativo paso a paso", "donde entrego mi constancia de vigencia", "no estoy asegurado que hago",
            "imss upq",
        ],
    },
    "sii_calificaciones": {
        "respuesta": (
            "**Calificaciones en el SII** (menú *Desempeño Escolar*)\n"
            "- **Boleta de calificaciones:** materias de los últimos dos cuatrimestres, promedios y créditos.\n"
            "- **Historial académico:** todas las materias cursadas por ciclo con su tipo de evaluación "
            "(ordinario, final, extraordinario, regularización…).\n"
            "- **Materias no acreditadas:** asignaturas reprobadas vigentes.\n"
            "- **Kardex:** todo tu plan de estudios: acreditadas, pendientes y no acreditadas.\n"
            "- Las calificaciones **parciales (P1, P2, P3)** del cuatrimestre actual están en *Seguimiento Cuatrimestral > "
            "Carga Académica Actual*.\n\n"
            "**Importante:**\n"
            "- La calificación mínima aprobatoria (competente) es **7.0**. **NP** = No Presentó (equivale a 0.0); **NC** = No Competente.\n"
            "- Si acumulas **5 o más materias no acreditadas**, no podrás llevar carga normal y deberás tramitar una **Carga "
            "Académica Especial** con tu tutor, tu director de programa y Orientación Educativa."
        ),
        "variantes": [
            "donde veo mis calificaciones", "como consulto mi boleta", "donde veo mi kardex", "historial academico en el sii",
            "cual es la calificacion minima aprobatoria", "con cuanto se aprueba", "que significa np", "que significa nc",
            "repruebo con 6", "materias no acreditadas", "cuantas materias puedo reprobar", "que pasa si repruebo 5 materias",
            "carga academica especial", "donde veo mis parciales", "calificaciones del primer parcial", "mi promedio general",
            "donde veo mi promedio", "desempeño escolar sii", "como se si aprobe", "que es no competente",
            "examen extraordinario", "regularizacion de materias", "materias reprobadas", "ver mi boleta de calificaciones",
            "cuantos creditos llevo", "que pasa si tengo muchas materias reprobadas", "me pusieron np", "no presente el examen",
            "consultar calificaciones finales", "tipos de evaluacion", "calificacion aprobatoria upq", "kardex del sii",
            "materias que me faltan", "avance de mi plan de estudios", "como saco mi promedio", "mis notas",
            "donde salen las calificaciones", "repetir materias", "calificaciones p1 p2 p3", "ya subieron calificaciones",
            "con cuanto se aprueba una materia", "calificacion minima para aprobar una materia", "cuanto necesito para pasar una materia",
            "con que calificacion paso la materia", "con 7 apruebo la materia",
        ],
    },
    "sii_pagos": {
        "respuesta": (
            "**Pagos en el SII** (menú *Pagos y Solicitud de Servicios*)\n"
            "1. En **Pagos en Proceso**, da clic en **Solicitar Servicio**, elige el concepto y presiona **Enviar Solicitud**.\n"
            "2. Se abre el portal **Multipagos de BBVA** (habilita las ventanas emergentes / pop-ups).\n\n"
            "**Formas de pago y tiempo en reflejarse:**\n"
            "- **Tarjeta de crédito o débito (Visa/Mastercard):** inmediato. Sube tu comprobante en el formulario de Servicios Estudiantiles.\n"
            "- **Cheque electrónico BBVA o transferencia CLABE:** hasta **72 horas**.\n"
            "- **Sucursal o Practicaja BBVA** (con la ficha de referencia): de **24 a 48 horas**. Practicaja no acepta "
            "centavos; si el monto los tiene, paga en ventanilla. Al terminar, presiona **Terminar Transacción**.\n\n"
            "En **Pagos Realizados** ves tu historial y recibos; en **Adeudos**, los pagos vencidos. Si un pago no aparece "
            "después del tiempo indicado, acude con tu comprobante a Servicios Escolares."
        ),
        "variantes": [
            "como pago en el sii", "como pago mi reinscripcion", "donde genero mi referencia de pago", "formas de pago",
            "puedo pagar con tarjeta", "pagar por transferencia", "cuanto tarda en reflejarse mi pago", "pague y no aparece",
            "multipagos bbva", "ficha de deposito", "pagar en practicaja", "practicaja no acepta centavos", "pagar en oxxo",
            "como veo mis adeudos", "tengo un adeudo", "pagos realizados", "donde descargo mi recibo de pago",
            "como solicito un servicio en el sii", "no se abre la pagina del banco", "pago en sucursal bbva",
            "cuantas horas tarda la transferencia", "referencia bancaria", "clabe para pagar", "comprobante de pago",
            "mi pago no se refleja", "como pago la colegiatura", "pagar en linea upq", "se puede pagar en efectivo",
            "pago con tarjeta de debito", "ventanas emergentes bbva", "donde pago los tramites", "pagos en proceso",
            "como saco la ficha de pago", "metodos de pago de la universidad", "el banco para pagar la upq",
            "ya pague y sigo con adeudo", "subir comprobante de pago", "terminar transaccion", "pago con cheque electronico",
            "como pagar en el banco",
        ],
    },
    "caal": {
        "respuesta": (
            "**CAAL — Centro de Auto Aprendizaje de Lenguas** (en el SII, menú *CAAL*)\n"
            "- **Reservations:** agenda sesiones en salas de práctica (*Make a Reservation*), clubes de conversación "
            "(*Conversation Schedule*) o tutorías (*Tutoring Schedule*).\n"
            "- **Reglas:** máximo **3 sesiones por día**; en horarios de alta demanda (12:00, 12:50, 14:00 y 14:50) solo "
            "1 sesión. Los sábados opera de **07:50 a 12:50** solo en *Reading in Module*, *Reading in Sofa* y *Multimedia*.\n"
            "- **Cancelaciones:** si no puedes asistir, cancela con el botón rojo. **3 faltas** generan una sanción que "
            "bloquea futuras reservaciones.\n"
            "- **CAAL Record:** tu historial de asistencias, cancelaciones y faltas.\n"
            "- **Materials:** materiales en PDF según tu nivel."
        ),
        "variantes": [
            "que es el caal", "centro de auto aprendizaje de lenguas", "como reservo en el caal", "make a reservation",
            "club de conversacion de ingles", "tutorias de ingles", "cuantas sesiones puedo reservar al dia", "caal sabados",
            "me sancionaron en el caal", "como cancelo una reservacion del caal", "faltas en el caal", "materiales de ingles en el sii",
            "caal record", "horario del caal", "reservar sala de practica de ingles", "conversation schedule",
            "tutoring schedule", "reading in module", "practicar ingles en la upq", "autoaprendizaje de idiomas",
            "no puedo reservar en el caal", "bloqueo de reservaciones", "cuantas faltas puedo tener en el caal",
            "caal horarios de alta demanda", "descargar materiales de mi nivel de ingles", "sesiones de ingles extra",
            "como uso el caal", "coordinacion de lenguas extranjeras", "multimedia caal", "reservaciones de ingles",
            "caal upq", "auto aprendizaje", "sala de idiomas", "como asisto al club de conversacion", "practica de ingles en el sii",
            "cancelar sesion caal", "historial de asistencias caal", "caal reglas", "reservar tutoria", "ingles caal",
        ],
    },
    "orientacion_educativa": {
        "respuesta": (
            "**Orientación Educativa y Seguimiento Médico** (en el SII, módulo confidencial)\n"
            "- **Solicitar atención** psicológica, pedagógica o de tutoría: da clic en **Solicitar Atención**, escribe el motivo "
            "y guarda. Solo puedes tener **una solicitud activa** a la vez y puedes cancelarla antes de que la agenden.\n"
            "- **Sesiones programadas:** ves fecha, hora y especialista; confirma tu asistencia o cancela. Para reprogramar, "
            "cancela y escribe a `rosalinda.salgado@upq.mx` con tu disponibilidad.\n"
            "- **Historial de sesiones** y, al cerrar la atención, puedes dejar un comentario.\n"
            "- **Seguimiento médico:** tus datos médicos básicos (enfermedades, discapacidades, tipo de sangre, NSS y estatus "
            "del seguro). Mantenlo actualizado para emergencias.\n\n"
            "Orientación Educativa: ext. 365."
        ),
        "variantes": [
            "necesito un psicologo", "apoyo psicologico", "orientacion educativa", "como pido una cita con el psicologo",
            "me siento mal y necesito hablar con alguien", "atencion psicologica en la upq", "tutoria", "como solicito tutoria",
            "apoyo pedagogico", "solicitar atencion en el sii", "reprogramar mi cita de orientacion", "cancelar cita con psicologo",
            "seguimiento medico en el sii", "actualizar mi tipo de sangre", "datos medicos en el sii", "tengo ansiedad",
            "estres por la escuela", "ayuda emocional", "la upq tiene psicologos", "es confidencial la orientacion",
            "sesiones programadas", "confirmar asistencia a mi sesion", "historial de sesiones", "correo de orientacion educativa",
            "me cuesta concentrarme en clase", "depresion", "asesoria pedagogica", "como hablo con un orientador",
            "atencion a la salud mental", "necesito apoyo con mis estudios", "cita de orientacion", "solicitud de atencion activa",
            "registrar una discapacidad", "estatus de mi seguro en el sii", "acompañamiento psicologico", "consejeria estudiantil",
            "tengo problemas personales", "quiero hablar con un tutor", "orientador vocacional", "salud mental upq",
        ],
    },
    "alta_baja_materias": {
        "respuesta": (
            "**Alta y baja de materias** (en el SII, durante los periodos del calendario escolar)\n"
            "1. En el **Panel Principal** aparece el botón **Solicitudes Altas y/o Bajas**.\n"
            "2. Da clic en **Solicitar Asignatura** (o **Solicitar Asignatura de Inglés**) para ver la oferta con grupo, "
            "cupo, inscritos, docente, aula y horario.\n"
            "3. Elige la materia y presiona **Agregar asignatura seleccionada**; se envía a autorización de tu **Director de Programa**.\n\n"
            "**Importante:** revisa el campo **Oportunidad**. Si la materia es en **segunda o tercera oportunidad**, al "
            "autorizarla se genera automáticamente la referencia de pago (recursamiento: 10.89 UMA) en *Pagos en Proceso*.\n\n"
            "Periodo para enero–abril 2027: **4 al 8 y 11 al 15 de enero de 2027**."
        ),
        "variantes": [
            "como doy de alta una materia", "como doy de baja una materia", "alta y baja de materias", "solicitar asignatura",
            "agregar una materia en el sii", "quitar una materia", "como me inscribo a una materia de ingles",
            "solicitud de altas y bajas", "quiero cambiar de grupo", "materia en segunda oportunidad", "tercera oportunidad",
            "quien autoriza mi alta de materia", "no me aparece el boton de altas", "como recurso una materia",
            "inscribir materia reprobada", "oferta de materias", "ver cupo de los grupos", "solicitar asignatura de ingles",
            "mi director no autoriza la materia", "agregar asignatura seleccionada", "se genera pago al dar de alta materia",
            "cambio de materias", "dar de baja asignatura", "como meto una materia", "como saco una materia de mi carga",
            "procedimiento de alta de materias", "alta de materias en el sii", "me falta una materia en mi horario",
            "quiero adelantar una materia", "materias disponibles para inscribir", "baja de una asignatura en el sii",
            "oportunidad de la materia", "alta de asignatura de ingles", "pedir una materia", "solicitar materia de otro grupo",
            "panel principal altas y bajas", "como agrego ingles", "cambiar materias del cuatrimestre", "registrar materia",
            "aprobacion del director de programa",
        ],
    },
    "sii_general": {
        "respuesta": (
            "**¿Qué puedes hacer en el SII?** (https://sistemaintegral.upq.edu.mx/alumnos.php, usuario = matrícula)\n"
            "- **Información personal:** consulta y actualiza teléfono, correo, estado civil (*Actualizar* > *Guardar*).\n"
            "- **Seguimiento cuatrimestral:** tu **horario de clases**, carga académica actual (aula, grupo, docente, parciales) "
            "e historial de cuatrimestres.\n"
            "- **Desempeño escolar:** boleta, historial académico, materias no acreditadas y kardex.\n"
            "- **Becas:** historial y estatus de tus solicitudes.\n"
            "- **Pagos y solicitud de servicios:** referencias de pago, constancias y adeudos.\n"
            "- **CAAL:** reservaciones para practicar idiomas.\n"
            "- **Bolsa de trabajo:** actualiza tu currículum UPQ, imprímelo o sube tu CV en PDF (máx. 5 MB).\n"
            "- **Orientación educativa y seguimiento médico.**\n"
            "- **Accesos directos:** calendario escolar, catálogo de cuotas, manual del SII, seguro facultativo, servicio social "
            "(requiere generalmente **45 materias aprobadas**), estancias y estadías y movilidad académica.\n\n"
            "Revisa el panel periódicamente para enterarte de convocatorias."
        ),
        "variantes": [
            "que puedo hacer en el sii", "para que sirve el sii", "donde veo mi horario de clases", "como veo mi horario",
            "como actualizo mis datos personales", "cambiar mi telefono en el sii", "actualizar mi correo en el sii",
            "secciones del sii", "manual del sii", "como subo mi cv al sii", "actualizar curriculum en el sii",
            "donde veo mi grupo y salon", "carga academica actual", "quien es mi profesor", "en que aula me toca",
            "historial de cuatrimestres", "que significa ni y ri", "seguimiento cuatrimestral", "imprimir mi cv con formato upq",
            "tamaño maximo del cv", "panel principal del sii", "que hay en el sistema integral", "funciones del sii",
            "donde veo mi informacion personal", "accesos directos del sii", "como uso el sistema integral", "guia del sii",
            "mi horario semanal", "donde veo mis materias inscritas", "mis datos de domicilio", "modulo de alumnos",
            "que es el sistema integral de informacion", "menu del sii", "horario de mis materias en el sii",
            "en que salon es mi clase", "cambiar mi estado civil en el sii", "como edito mi perfil del sii",
            "donde aparece mi docente", "subir curriculum pdf", "que opciones tiene el sii",
        ],
    },
}

INTENCIONES.update(NUEVAS_INTENCIONES_4)

for _intencion, _extra in VARIANTES_EXTRA.items():
    INTENCIONES[_intencion]["variantes"].extend(_extra)


def construir_dataframe() -> pd.DataFrame:
    filas = []
    for intencion, datos in INTENCIONES.items():
        for texto in datos["variantes"]:
            filas.append({"texto": texto, "intencion": intencion, "respuesta": datos["respuesta"]})
    df = pd.DataFrame(filas)
    # Garantiza que no haya preguntas duplicadas con etiquetas distintas
    df = df.drop_duplicates(subset=["texto", "intencion"]).reset_index(drop=True)
    return df


if __name__ == "__main__":
    df = construir_dataframe()
    salida = Path(__file__).resolve().parent / "corpus_upq.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    resumen = df["intencion"].value_counts()
    print(f"Corpus guardado en {salida}")
    print(f"Total de ejemplos: {len(df)} | Intenciones: {df['intencion'].nunique()}")
    print(f"Variantes por intención: min={resumen.min()} max={resumen.max()}")

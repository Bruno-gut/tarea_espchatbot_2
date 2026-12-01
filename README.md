# Pol-IA — Asistente virtual de la UPQ con aprendizaje supervisado

**Pol-IA** es un asistente virtual que responde preguntas frecuentes sobre la **Universidad Politécnica de Querétaro (UPQ)** usando un modelo de **aprendizaje supervisado** entrenado y ejecutado **localmente** (TF-IDF + SVM lineal con scikit-learn). No se usa ninguna API comercial ni servicio en la nube.

El nombre **Pol-IA** está inspirado en **Poli**, una de las mascotas de la UPQ (los cardenales Polo y Poli), combinado con **IA** (inteligencia artificial). La interfaz usa detalles en rojo, el color institucional.

**Tarea especial 2/2 · FIA**

**Integrantes del equipo:**
- _Nombre completo 1_
- _Nombre completo 2_
- _Nombre completo 3_

---

## Resultados en resumen

| Algoritmo | F1-macro validación cruzada (5-fold) | F1-macro prueba | Accuracy prueba |
|---|---|---|---|
| **SVM lineal (elegido)** | **0.790 ± 0.007** | **0.819** | **0.816** |
| Regresión Logística | 0.789 ± 0.007 | 0.817 | 0.818 |
| Naive Bayes Multinomial | 0.771 ± 0.014 | 0.776 | 0.788 |
| KNN (k=5, coseno) | 0.703 ± 0.016 | 0.690 | 0.701 |

- Corpus: **1,955 preguntas**, **48 intenciones** (47 temas de la UPQ, incluida una por cada carrera, + `fuera_de_dominio`), 40–50 variantes por intención. SVM y Regresión Logística empatan en validación cruzada; el SVM gana en prueba.
- Fallback con umbral **τ = 0.40**: se responde ≈ 82 % de las preguntas válidas con ≈ 92 % de acierto, y se rechaza ≈ 92 % de las preguntas ajenas a la UPQ que el modelo nunca vio.
- **Diálogo de varios turnos** para transporte y talleres: el bot pregunta qué ruta o qué tipo de taller (deportivo/cultural) te interesa y luego desglosa paradas u horarios.
- Análisis completo (matrices de confusión, métricas por clase, análisis de errores y elección del umbral) en [`notebook_modelo_upq.ipynb`](notebook_modelo_upq.ipynb).

---

## Estructura del repositorio

```
chatbot-tarea-2/
├── app.py                       # Interfaz de chat (Gradio): carga el modelo, aplica fallback y responde
├── entrenar.py                  # Script de entrenamiento: compara 4 modelos y exporta los .pkl
├── preprocesamiento.py          # Limpieza de texto compartida por notebook, entrenamiento y app
├── dialogo.py                   # Preguntas de seguimiento y horarios de rutas y talleres
├── croquis.py                   # Croquis del campus 28x28 (matplotlib) y búsqueda de salones
├── notebook_modelo_upq.ipynb    # Ciclo de vida completo del modelo, documentado y con resultados
├── requirements.txt
├── assets/logo_upq.png          # Logo de la UPQ que se muestra en el encabezado
├── datos/
│   ├── base_de_conocimiento_oficial_upq.md   # Información oficial de la UPQ (fuente)
│   ├── guia_costos_y_manual_sii_upq.md       # Catálogo de cuotas, seguro facultativo y manual del SII (fuente)
│   ├── construir_corpus.py                   # Genera el CSV a partir de las intenciones y variantes
│   └── corpus_upq.csv                        # Dataset final: texto, intencion, respuesta
└── modelos/
    ├── modelo.pkl               # SVM lineal calibrado (entrenado con todo el corpus)
    ├── vectorizador.pkl         # TF-IDF (palabras 1-2 + caracteres 2-5) ajustado
    ├── respuestas.json          # intención -> respuesta oficial
    └── config.json              # umbral de confianza y clase de rechazo
```

---

## Cómo ejecutarlo paso a paso

> Requisitos: **Python 3.12 o superior** y `git`. Los comandos están para Windows (PowerShell); en Linux/macOS cambia la activación del entorno por `source .venv/bin/activate`.

### 1. Clonar el repositorio

```powershell
git clone https://github.com/Bruno-gut/chatbot-tarea-2.git
cd chatbot-tarea-2
```

### 2. Crear y activar el entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> Si PowerShell bloquea el script de activación, ejecuta antes: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

### 3. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 4. (Opcional) Regenerar el corpus CSV

El archivo `datos/corpus_upq.csv` ya está incluido. Si modificas intenciones o variantes en `datos/construir_corpus.py`:

```powershell
python datos/construir_corpus.py
```

### 5. Entrenar el modelo

Los archivos `.pkl` ya están incluidos en `modelos/`, así que este paso es opcional. Hay dos formas de entrenar:

**a) Script** — compara los 4 algoritmos, imprime métricas y exporta los artefactos:

```powershell
python entrenar.py
```

**b) Notebook** — el ciclo de vida completo con gráficas y explicaciones:

```powershell
jupyter notebook notebook_modelo_upq.ipynb
```

Ejecuta todas las celdas (*Run → Run All Cells*). La última sección guarda `modelo.pkl`, `vectorizador.pkl`, `respuestas.json` y `config.json` en `modelos/`.

### 6. Levantar la interfaz de chat

```powershell
python app.py
```

Abre en el navegador **http://127.0.0.1:7860** y escribe tu pregunta a Pol-IA. Debajo de cada respuesta se muestra la intención detectada y la confianza del modelo.

---

## Cómo funciona

```
pregunta ──► limpiar_texto ──► TF-IDF ──► SVM calibrado ──► (intención, confianza)
                                                                │
                      ┌─────────────────────────────────────────┤
                      ▼                                         ▼
        intención = fuera_de_dominio                confianza < 0.40 ?
        o confianza < 0.40  ──► FALLBACK            no ──► respuesta oficial de la intención
```

1. **Corpus** (`datos/corpus_upq.csv`): cada fila es una forma de preguntar algo (`texto`), su etiqueta (`intencion`) y la respuesta oficial (`respuesta`), redactada a partir de `base_de_conocimiento_oficial_upq.md`.
2. **Limpieza** (`preprocesamiento.py`): minúsculas, sin acentos, sin signos de puntuación y sin *stopwords* (se conservan los interrogativos *qué, cuándo, dónde…* porque distinguen intenciones).
3. **Vectorización TF-IDF**: combinación de n-gramas de palabras (1-2) y de caracteres (2-5). Los de caracteres hacen al modelo robusto a faltas de ortografía (*"contrasena"*, *"kiero"*) y a variaciones de una palabra (*titulo / titularme*).
4. **Clasificación**: SVM lineal (`LinearSVC`) envuelto en `CalibratedClassifierCV` para obtener probabilidades.
5. **Fallback**: si el modelo predice `fuera_de_dominio` o su confianza es menor a 0.40, el chatbot pide reformular la pregunta en lugar de arriesgarse a dar información equivocada.
6. **Diálogo (rutas y talleres)**: cuando la intención es `transporte_escolar` o `talleres_cocurriculares`, `dialogo.py` busca en la pregunta la ruta (número, nombre o parada, ej. *"plaza del sol"* → Ruta 04) o el taller (*"yoga"*, *"deportivos"*). Si lo encuentra, muestra directamente la tabla de horarios; si no, pregunta *"¿Qué ruta te interesa?"* o *"¿deportivos o culturales?"* y, con la siguiente respuesta del usuario (*"la 2"*, *"culturales"*), desglosa los horarios. El modelo de ML decide el **tema**; el diálogo resuelve el **detalle**.

```
Usuario: ¿hay transporte escolar?     Bot: Hay 6 rutas… ¿Qué ruta te interesa?
Usuario: la 2                          Bot: Ruta 02 – Pedro Escobedo (tabla de 14 paradas con horario matutino y vespertino)
```

### Croquis del campus (imagen 28 x 28)

`croquis.py` representa el campus como una matriz de **28 x 28 píxeles** (fondo negro, edificios en blanco) y la dibuja con **matplotlib**. Cuando preguntas por un edificio, un laboratorio o un salón, Pol-IA responde con el texto y la imagen, con el edificio **resaltado en amarillo**.

- **Códigos de salón:** `<EDIFICIO>-<PLANTA><SALÓN>`. Edificio: LT1, A, B, C, D (Biblioteca), CI (CIDEA) o CA (CAPTA); planta: 1 = baja, 2 = alta; luego dos dígitos del salón. Ej. **B-102** = Edificio B, planta baja, salón 02.
- **Lugares:** salas isópticas y salones de cómputo (B y C), laboratorio de redes (C), talleres de Automotriz (CIDEA y CAPTA), sala 3D y laboratorios de Manufactura (LT1), Centro de Idiomas (A).
- Un código inválido (ej. *E-101* o *B-305*) se explica en lugar de dibujarse mal.

```powershell
python croquis.py   # genera croquis_campus.png, croquis_B.png y croquis_CA_CI.png de ejemplo
```

### Intenciones

- **Institucionales:** `saludo`, `despedida`, `sobre_polia`, `contacto_ubicacion`, `directorio_extensiones`, `historia_identidad`, `mision_vision_valores`, `mapa_campus`.
- **Oferta educativa:** `oferta_educativa`, `duracion_carrera`, `posgrados` y una intención por carrera con su misión, visión, perfiles y mapa curricular: `carrera_mecatronica`, `carrera_itiid`, `carrera_automotriz`, `carrera_idia`, `carrera_manufactura`, `carrera_administracion`, `carrera_comercio`.
- **Ingreso y trámites:** `admision_nuevo_ingreso`, `equivalencia_revalidacion`, `movilidad_nacional`, `becas`, `calendario_escolar`, `servicio_social`, `estancias_estadias`, `formacion_dual_bolsa_trabajo`, `titulacion`, `contrasena_sii`.
- **Costos y SII:** `costos_inscripcion`, `costos_documentos`, `certificacion_industria40`, `servicios_laboratorio`, `seguro_facultativo`, `sii_general`, `sii_calificaciones`, `sii_pagos`, `alta_baja_materias`, `caal`, `orientacion_educativa`.
- **Servicios:** `casilleros`, `biblioteca`, `horarios_atencion`, `prestamo_material_deportivo`, `centro_idiomas`, `talleres_cocurriculares`, `equipos_representativos`, `transporte_escolar`.
- **Rechazo:** `fuera_de_dominio`.

### ¿Por qué SVM?

Obtuvo el mejor F1-macro en validación cruzada y en prueba. TF-IDF produce vectores de miles de dimensiones, muy dispersos, con pocos ejemplos por clase: el escenario donde un clasificador lineal de margen máximo generaliza mejor. Naive Bayes sufre porque sus supuestos de independencia no se cumplen con n-gramas solapados, y KNN depende de que exista una pregunta de entrenamiento casi idéntica. La justificación completa está en la sección 7 del notebook.

---

## Fuente de la información

Toda la información de las respuestas proviene de información oficial de la UPQ (sitio https://www.upq.mx, convocatorias y calendario escolar 2026–2027), recopilada en `datos/base_de_conocimiento_oficial_upq.md`.

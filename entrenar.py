"""
Entrenamiento del modelo final del chatbot UPQ (versión script del notebook).

Pasos:
  1. Carga datos/corpus_upq.csv
  2. Limpia el texto (preprocesamiento.limpiar_texto)
  3. Separa entrenamiento / prueba (80/20 estratificado, semilla fija)
  4. Vectoriza con TF-IDF (ajustado SOLO con entrenamiento)
  5. Entrena y evalúa 4 algoritmos supervisados con el mismo split
     y la misma validación cruzada (5-fold estratificada, F1-macro)
  6. Reentrena el modelo seleccionado con TODO el corpus y guarda:
       modelos/modelo.pkl, modelos/vectorizador.pkl, modelos/respuestas.json, modelos/config.json

Ejecutar:
    python entrenar.py
"""

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import FeatureUnion, make_pipeline
from sklearn.svm import LinearSVC

from preprocesamiento import limpiar_texto

RAIZ = Path(__file__).resolve().parent
RUTA_CORPUS = RAIZ / "datos" / "corpus_upq.csv"
DIR_MODELOS = RAIZ / "modelos"
SEMILLA = 42

# Modelo y umbral elegidos para la app (justificación en el notebook, secciones 7 y 9)
MODELO_FINAL = "SVM (LinearSVC)"
UMBRAL_CONFIANZA = 0.40
CLASE_RECHAZO = "fuera_de_dominio"


def crear_vectorizador() -> FeatureUnion:
    """
    TF-IDF combinado (concatenación de dos matrices dispersas):
      - palabras: unigramas + bigramas  -> captura frases como "servicio social"
      - caracteres (char_wb, 2-5)       -> robusto a faltas de ortografía y a
                                           variaciones morfológicas (titulo/titularme)
    sublinear_tf usa 1 + log(tf) para amortiguar términos repetidos.
    """
    return FeatureUnion([
        ("palabras", TfidfVectorizer(analyzer="word", ngram_range=(1, 2), sublinear_tf=True)),
        ("caracteres", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True)),
    ])


def crear_modelos() -> dict:
    """Los 4 algoritmos supervisados comparados. Todos exponen predict_proba (necesario para el fallback)."""
    return {
        "SVM (LinearSVC)": CalibratedClassifierCV(
            LinearSVC(C=1.0, class_weight="balanced", random_state=SEMILLA), cv=3
        ),
        "Regresión Logística": LogisticRegression(C=10.0, max_iter=2000, class_weight="balanced"),
        "Naive Bayes Multinomial": MultinomialNB(alpha=0.1),
        "KNN (k=5, coseno)": KNeighborsClassifier(n_neighbors=5, metric="cosine", weights="distance"),
    }


def main() -> None:
    df = pd.read_csv(RUTA_CORPUS)
    df["texto_limpio"] = df["texto"].apply(limpiar_texto)
    X, y = df["texto_limpio"], df["intencion"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEMILLA
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

    print(f"Corpus: {len(df)} ejemplos, {y.nunique()} intenciones | train={len(X_train)} test={len(X_test)}\n")
    print(f"{'Modelo':<26}{'F1-macro CV (±std)':>22}{'F1-macro test':>16}{'Accuracy test':>16}")
    for nombre, modelo in crear_modelos().items():
        # Pipeline: el TF-IDF se reajusta dentro de cada fold (sin fuga de información)
        pipe = make_pipeline(crear_vectorizador(), modelo)
        cv_scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="f1_macro")
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        print(
            f"{nombre:<26}{cv_scores.mean():>14.3f} ± {cv_scores.std():.3f}"
            f"{f1_score(y_test, y_pred, average='macro'):>16.3f}{accuracy_score(y_test, y_pred):>16.3f}"
        )

    # Reporte detallado del modelo elegido sobre el conjunto de prueba
    vectorizador = crear_vectorizador()
    modelo = crear_modelos()[MODELO_FINAL]
    modelo.fit(vectorizador.fit_transform(X_train), y_train)
    print(f"\nReporte de clasificación — {MODELO_FINAL} (conjunto de prueba):")
    print(classification_report(y_test, modelo.predict(vectorizador.transform(X_test)), zero_division=0))

    # Modelo de producción: se reentrena con el 100 % del corpus
    vectorizador = crear_vectorizador()
    modelo = crear_modelos()[MODELO_FINAL]
    modelo.fit(vectorizador.fit_transform(X), y)

    DIR_MODELOS.mkdir(exist_ok=True)
    joblib.dump(modelo, DIR_MODELOS / "modelo.pkl")
    joblib.dump(vectorizador, DIR_MODELOS / "vectorizador.pkl")
    respuestas = df.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()
    (DIR_MODELOS / "respuestas.json").write_text(
        json.dumps(respuestas, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (DIR_MODELOS / "config.json").write_text(
        json.dumps({"modelo": MODELO_FINAL, "umbral_confianza": UMBRAL_CONFIANZA, "clase_rechazo": CLASE_RECHAZO},
                   ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Artefactos guardados en {DIR_MODELOS}: modelo.pkl, vectorizador.pkl, respuestas.json, config.json")


if __name__ == "__main__":
    main()

"""
AutoShortlist
===============

Este archivo implementa un servicio HTTP sencillo que expone un endpoint para
evaluar y preseleccionar candidatos de forma automática. El servicio se basa en
FastAPI y utiliza spaCy junto con scikit‑learn para procesar y clasificar
información textual. La lógica de negocio aquí contenida es un esqueleto que
debe ajustarse a los criterios concretos del proceso de reclutamiento.

**Instalación de modelos de spaCy**

El ejemplo utiliza el modelo `en_core_web_sm`. Para que funcione es necesario
descargarlo previamente con:

```bash
python -m spacy download en_core_web_sm
```

**Uso**

```bash
uvicorn autoshortlist.main:app --reload
```

Luego se puede hacer una solicitud POST a `/shortlist` con un cuerpo JSON que
contenga los datos del candidato. El endpoint devolverá una puntuación y una
decisión (preseleccionado o rechazado).
"""

from __future__ import annotations

import logging
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

try:
    import spacy
except ImportError:
    spacy = None  # spaCy es opcional hasta instalarlo

try:
    from sklearn.linear_model import LogisticRegression
    from sklearn.feature_extraction.text import TfidfVectorizer
    import numpy as np
except ImportError:
    LogisticRegression = None  # scikit‑learn es opcional hasta instalarlo
    TfidfVectorizer = None
    np = None


logger = logging.getLogger(__name__)


class Candidate(BaseModel):
    """Datos básicos de un candidato para la preselección."""

    name: str = Field(..., description="Nombre del candidato")
    resume_text: str = Field(..., description="Texto extraído del currículum")
    skills: List[str] = Field(default_factory=list, description="Habilidades declaradas")
    github_profile_url: str | None = Field(None, description="URL del perfil de GitHub")
    linkedin_url: str | None = Field(None, description="URL del perfil de LinkedIn")


class ShortlistResponse(BaseModel):
    """Respuesta del servicio de preselección."""

    candidate_name: str
    score: float
    shortlisted: bool
    reason: str


def load_nlp_model(model_name: str = "en_core_web_sm"):
    """Carga un modelo de spaCy si está disponible.

    Parameters
    ----------
    model_name: str
        Nombre del modelo a cargar.

    Returns
    -------
    nlp
        Objeto spaCy o `None` si spaCy no está instalado.
    """
    if spacy is None:
        logger.warning("spaCy no está instalado. Algunas funcionalidades estarán deshabilitadas.")
        return None
    try:
        return spacy.load(model_name)
    except OSError as exc:
        logger.warning(f"No se pudo cargar el modelo '{model_name}': {exc}")
        return None


def compute_candidate_score(candidate: Candidate, nlp) -> float:
    """Calcula una puntuación numérica para un candidato.

    Esta función emplea un modelo de clasificación básico para evaluar la
    adecuación de un candidato. Actualmente se usa un vectorizador TF‑IDF y un
    modelo de regresión logística entrenado de manera artificial con ejemplos
    genéricos. Esta lógica sirve únicamente como ilustración y debe
    reemplazarse por un algoritmo entrenado con datos reales.

    Parameters
    ----------
    candidate: Candidate
        Los datos del candidato.
    nlp
        Modelo de spaCy para procesar el texto (opcional).

    Returns
    -------
    float
        Puntuación de 0 a 1 donde valores altos indican mayor idoneidad.
    """
    if LogisticRegression is None or TfidfVectorizer is None:
        logger.warning("scikit‑learn no está instalado. Devolviendo puntuación dummy.")
        # Puntuación aleatoria determinística basada en longitud del texto y número de skills
        return min(len(candidate.resume_text) / 1000.0 + len(candidate.skills) * 0.1, 1.0)

    # Datos de ejemplo ficticios para entrenar el modelo base
    examples = [
        "Desarrollador de software con experiencia en Python y Django",
        "Ingeniera de datos con conocimiento en SQL y Big Data",
        "Gerente de proyectos sin experiencia técnica",
    ]
    labels = [1, 1, 0]  # 1= idóneo, 0= no idóneo

    vectorizer = TfidfVectorizer()
    X_train = vectorizer.fit_transform(examples)
    model = LogisticRegression()
    model.fit(X_train, labels)

    # Vectorizar el CV del candidato
    candidate_features = vectorizer.transform([candidate.resume_text])
    proba = model.predict_proba(candidate_features)[0, 1]

    # Ajuste simple por número de habilidades declaradas
    proba += len(candidate.skills) * 0.02
    return float(max(min(proba, 1.0), 0.0))


def classify_candidate(score: float, threshold: float = 0.5) -> bool:
    """Decide si un candidato debe ser preseleccionado.

    Parameters
    ----------
    score: float
        Puntuación obtenida por el candidato.
    threshold: float
        Umbral de clasificación.

    Returns
    -------
    bool
        True si el candidato supera el umbral, False en caso contrario.
    """
    return score >= threshold


app = FastAPI(title="AutoShortlist API", description="Servicio de preselección automática de candidatos", version="0.1.0")

nlp_model = load_nlp_model()


@app.post("/shortlist", response_model=ShortlistResponse)
async def shortlist_candidate(candidate: Candidate) -> ShortlistResponse:
    """Endpoint que recibe un candidato y devuelve una decisión de preselección.

    La función calcula una puntuación basada en el texto del CV y las habilidades,
    luego compara con un umbral para decidir si el candidato pasa a la siguiente
    fase. Se devuelve un mensaje justificando la decisión.
    """
    try:
        score = compute_candidate_score(candidate, nlp_model)
    except Exception as exc:
        logger.exception("Error al calcular la puntuación del candidato")
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    shortlisted = classify_candidate(score)
    reason = (
        "El candidato cumple con los criterios mínimos." if shortlisted else "El perfil no alcanza el umbral requerido."
    )

    return ShortlistResponse(
        candidate_name=candidate.name,
        score=score,
        shortlisted=shortlisted,
        reason=reason,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
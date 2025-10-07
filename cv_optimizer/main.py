"""
CV Optimizer
============

Este módulo ofrece utilidades para mejorar y adaptar un CV (currículum) a una
oferta de trabajo específica. Se basa en técnicas de NLP y en el uso de la
API de OpenAI para reescribir secciones del CV de modo que pasen filtros ATS
(Applicant Tracking System) y destaquen las competencias más relevantes.

Funciones principales:

* `extract_text_from_pdf`: Extrae el texto de un archivo PDF.
* `optimize_cv`: Utiliza OpenAI para generar una versión optimizada del CV.

Para utilizar el servicio de OpenAI debe configurarse la variable de entorno
`OPENAI_API_KEY` con un token válido.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Optional

try:
    from pdfminer.high_level import extract_text
except ImportError:
    extract_text = None  # pdfminer.six no está instalado

try:
    import openai
except ImportError:
    openai = None  # openai no está instalado

logger = logging.getLogger(__name__)


def extract_text_from_pdf(pdf_path: str | Path) -> str:
    """Extrae texto de un archivo PDF.

    Parameters
    ----------
    pdf_path: str | Path
        Ruta al archivo PDF.

    Returns
    -------
    str
        Texto plano extraído del documento. Si la librería de extracción no está
        disponible, se devuelve una cadena vacía.
    """
    if extract_text is None:
        logger.warning("pdfminer.six no está instalado; no se puede extraer texto de PDF.")
        return ""
    pdf_path = Path(pdf_path)
    if not pdf_path.is_file():
        raise FileNotFoundError(f"No se encuentra el archivo PDF: {pdf_path}")
    try:
        return extract_text(pdf_path)
    except Exception as exc:
        logger.exception("Error al extraer texto del PDF")
        raise exc


def call_openai_api(prompt: str, model: str = "gpt-3.5-turbo", temperature: float = 0.7) -> str:
    """Envía un prompt a la API de OpenAI y devuelve la respuesta.

    Esta función es un envoltorio del cliente de OpenAI. Antes de invocarla
    asegúrate de que la variable de entorno `OPENAI_API_KEY` esté configurada.

    Parameters
    ----------
    prompt: str
        Instrucción o contexto enviado al modelo de lenguaje.
    model: str
        Nombre del modelo a utilizar.
    temperature: float
        Parámetro de temperatura para controlar la creatividad.

    Returns
    -------
    str
        Texto generado por OpenAI. Si `openai` no está instalado, devuelve una
        cadena con un mensaje predeterminado.
    """
    if openai is None:
        logger.warning("openai no está instalado; devolviendo respuesta predeterminada.")
        return "[Respuesta simulada de OpenAI]"
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        logger.error("No se definió OPENAI_API_KEY en el entorno.")
        raise EnvironmentError("OPENAI_API_KEY no configurado")
    openai.api_key = api_key
    try:
        # Uso de la API de chat completions para mayor coherencia
        completion = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
        )
        return completion.choices[0].message["content"].strip()
    except Exception as exc:
        logger.exception("Error al llamar a la API de OpenAI")
        raise exc


def optimize_cv(cv_text: str, job_description: str, model: str = "gpt-3.5-turbo") -> str:
    """Genera una versión optimizada del currículum para una oferta determinada.

    La función construye un prompt para que el modelo de lenguaje resuma y
    reorganice la información del CV de modo que destaque las habilidades
    relevantes para el puesto objetivo. Devuelve el texto optimizado.

    Parameters
    ----------
    cv_text: str
        Texto original del currículum.
    job_description: str
        Descripción de la oferta laboral a la que se adapta el CV.
    model: str
        Identificador del modelo de OpenAI a utilizar.

    Returns
    -------
    str
        Texto del CV optimizado.
    """
    prompt = (
        "Eres un asistente experto en redacción de currículums. A partir del CV "
        "original y la descripción de una oferta de trabajo, redacta una nueva "
        "versión del CV que sea concisa, se enfoque en las habilidades y "
        "experiencias relevantes para la oferta, y utilice un formato adecuado "
        "para sistemas ATS.\n\n"
        f"CV original:\n{cv_text}\n\n"
        f"Descripción de la oferta:\n{job_description}\n\n"
        "CV optimizado:"
    )
    return call_openai_api(prompt, model=model)


def main(pdf_path: Optional[str] = None, job_description: Optional[str] = None) -> None:
    """Ejemplo de uso desde línea de comandos.

    Si se proporciona un `pdf_path` se extraerá el texto y se generará un CV
    optimizado según la `job_description`. El resultado se imprime en stdout.

    Parameters
    ----------
    pdf_path: Optional[str]
        Ruta al CV en PDF.
    job_description: Optional[str]
        Texto de la oferta. Si no se proporciona, se solicitará por entrada
        estándar.
    """
    if not pdf_path:
        raise ValueError("Debe proporcionar la ruta al CV en PDF.")
    cv_text = extract_text_from_pdf(pdf_path)
    if not job_description:
        # Leer descripción de la oferta desde stdin
        print("Introduce la descripción de la oferta y finaliza con Ctrl+D/Ctrl+Z:")
        job_description = "".join(iter(input, ""))
    optimized = optimize_cv(cv_text, job_description)
    print("=== CV Optimizado ===\n")
    print(optimized)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Optimiza un currículum en PDF para una oferta concreta.")
    parser.add_argument("pdf_path", help="Ruta al archivo PDF del CV")
    parser.add_argument("--job", help="Descripción de la oferta", required=False)
    args = parser.parse_args()
    main(args.pdf_path, args.job)
"""
Feedback AI
===========

Este módulo genera mensajes de retroalimentación personalizados para candidatos
que no fueron seleccionados durante un proceso de reclutamiento. La intención
es ofrecer una respuesta honesta y empática que destaque puntos fuertes y
recomiende áreas de mejora sin desmotivar. La función principal utiliza la
API de OpenAI, aunque puede reemplazarse por cualquier LLM o heurística.

Uso de ejemplo:

```python
from feedback_ai.main import generate_feedback

message = generate_feedback(
    candidate_name="María",
    position="Desarrolladora Backend",
    strengths=["sólidos conocimientos en Python", "buena comunicación"],
    improvement_areas=["experiencia en servicios cloud"],
)
print(message)
```
"""

from __future__ import annotations

import logging
import os
from typing import List, Optional

try:
    import openai
except ImportError:
    openai = None


logger = logging.getLogger(__name__)


def generate_feedback(
    candidate_name: str,
    position: str,
    strengths: Optional[List[str]] = None,
    improvement_areas: Optional[List[str]] = None,
    model: str = "gpt-3.5-turbo",
    language: str = "es",
) -> str:
    """Genera un mensaje de retroalimentación para un candidato rechazado.

    Parameters
    ----------
    candidate_name: str
        Nombre del candidato.
    position: str
        Puesto al que aplicó.
    strengths: list[str], optional
        Lista de fortalezas observadas durante el proceso.
    improvement_areas: list[str], optional
        Áreas de mejora sugeridas.
    model: str
        Modelo de OpenAI a utilizar.
    language: str
        Idioma del mensaje ("es" para español).

    Returns
    -------
    str
        Mensaje generado para el candidato.
    """
    strengths = strengths or []
    improvement_areas = improvement_areas or []
    strengths_text = "; ".join(strengths) if strengths else ""
    improvement_text = "; ".join(improvement_areas) if improvement_areas else ""

    prompt = (
        f"Redacta un correo en {language} para {candidate_name} agradeciendo su participación en el proceso "
        f"de selección para el puesto de {position}. Sé amable y empático. "
        "Destaca de forma breve sus fortalezas y sugiere amablemente áreas de mejora, sin desanimar. "
    )
    if strengths_text:
        prompt += f"Fortalezas observadas: {strengths_text}. "
    if improvement_text:
        prompt += f"Áreas de mejora: {improvement_text}. "
    prompt += (
        "Explica que aunque no fue seleccionado en esta ocasión, le invitamos a mantenerse en contacto y postular a futuras ofertas."
    )

    if openai is None:
        logger.warning("openai no está instalado; generando mensaje alternativo.")
        return _fallback_message(candidate_name, position, strengths_text, improvement_text, language)
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        logger.error("No se definió OPENAI_API_KEY en el entorno.")
        return _fallback_message(candidate_name, position, strengths_text, improvement_text, language)
    openai.api_key = api_key
    try:
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.6,
        )
        return response.choices[0].message["content"].strip()
    except Exception:
        logger.exception("Error al generar la retroalimentación con OpenAI")
        return _fallback_message(candidate_name, position, strengths_text, improvement_text, language)


def _fallback_message(candidate_name: str, position: str, strengths: str, improvement: str, language: str) -> str:
    """Crea un mensaje de retroalimentación sin utilizar la API de OpenAI."""
    msg = [
        f"Hola {candidate_name},", "", f"Gracias por tu interés en el puesto de {position} y por el tiempo invertido en participar en nuestro proceso de selección.",
    ]
    if strengths:
        msg.append(f"Queremos reconocer tus fortalezas: {strengths}.")
    if improvement:
        msg.append(f"Consideramos que podrías fortalecer tu perfil en: {improvement}.")
    msg.append(
        "Aunque en esta ocasión hemos decidido continuar con otros candidatos, te animamos a mantener el contacto y a postular a futuras oportunidades que se ajusten a tu perfil."
    )
    msg.append("¡Te deseamos éxito en tus próximos proyectos!")
    return "\n".join(msg)


if __name__ == "__main__":
    # Ejemplo sencillo
    print(
        generate_feedback(
            candidate_name="Juan",
            position="Ingeniero de Software",
            strengths=["gran capacidad analítica", "trabajo en equipo"],
            improvement_areas=["experiencia con frameworks web"],
        )
    )
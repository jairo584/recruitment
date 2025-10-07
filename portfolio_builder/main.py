"""
Portfolio Builder
=================

Genera un portafolio web sencillo a partir de los proyectos públicos de un
usuario de GitHub. Utiliza Flask para servir el contenido y la API de GitHub
para obtener la información de los repositorios. Este módulo es un ejemplo
minimalista y puede extenderse para personalizar plantillas, integrar bases de
datos o realizar autenticación.

Para hacer uso de la API de GitHub de forma autenticada (y evitar límites de
ratas), define la variable de entorno `GITHUB_TOKEN` con un token válido.
"""

from __future__ import annotations

import os
from typing import List, Dict

import requests
from flask import Flask, render_template_string


app = Flask(__name__)

GITHUB_API_URL = "https://api.github.com"


def fetch_github_repos(username: str, max_repos: int = 5) -> List[Dict[str, str]]:
    """Obtiene los repositorios públicos de un usuario de GitHub ordenados por estrellas.

    Parameters
    ----------
    username: str
        Nombre de usuario en GitHub.
    max_repos: int
        Número máximo de repositorios a devolver.

    Returns
    -------
    list
        Lista de diccionarios con información básica de cada repositorio.
    """
    headers = {}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    url = f"{GITHUB_API_URL}/users/{username}/repos"
    params = {"per_page": 100, "sort": "updated"}
    response = requests.get(url, headers=headers, params=params, timeout=10)
    if response.status_code != 200:
        raise RuntimeError(f"Error al consultar la API de GitHub: {response.status_code} {response.text}")
    repos = response.json()
    # Ordenar por número de estrellas descendente
    repos_sorted = sorted(repos, key=lambda r: r.get("stargazers_count", 0), reverse=True)
    selected = repos_sorted[:max_repos]
    simplified = [
        {
            "name": repo.get("name"),
            "description": repo.get("description"),
            "stars": repo.get("stargazers_count", 0),
            "url": repo.get("html_url"),
            "language": repo.get("language"),
        }
        for repo in selected
    ]
    return simplified


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Portafolio de {{ username }}</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 2rem; }
    h1 { color: #333; }
    .repo { border-bottom: 1px solid #ddd; padding: 1rem 0; }
    .repo:last-child { border-bottom: none; }
    .repo h2 { margin: 0; font-size: 1.3rem; }
    .repo p { margin: 0.5rem 0; color: #555; }
    .repo .meta { font-size: 0.9rem; color: #888; }
  </style>
</head>
<body>
  <h1>Portafolio de {{ username }}</h1>
  {% for repo in repos %}
    <div class="repo">
      <h2><a href="{{ repo.url }}">{{ repo.name }}</a></h2>
      {% if repo.description %}<p>{{ repo.description }}</p>{% endif %}
      <div class="meta">
        ⭐ {{ repo.stars }}
        {% if repo.language %}• {{ repo.language }}{% endif %}
      </div>
    </div>
  {% endfor %}
</body>
</html>
"""


@app.route("/portfolio/<username>")
def portfolio(username: str):
    """Ruta que genera el portafolio para un usuario de GitHub."""
    try:
        repos = fetch_github_repos(username)
    except Exception as exc:
        return f"Error al obtener repositorios: {exc}", 500
    return render_template_string(HTML_TEMPLATE, username=username, repos=repos)


if __name__ == "__main__":
    # Ejecutar el servidor Flask para pruebas locales
    app.run(host="0.0.0.0", port=5000, debug=True)
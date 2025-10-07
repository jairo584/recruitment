"""
Competitor Talent Scanner
========================

Este módulo define un spider básico con Scrapy para rastrear vacantes de
competidores y extraer información sobre puestos, requisitos y tendencias.
La finalidad es identificar habilidades demandadas y volúmenes de contratación.

Para ejecutar el spider desde línea de comandos:

```bash
python competitor_talent_scanner/main.py --url https://ejemplo.com/jobs --domain ejemplo.com
```

Esto guardará los resultados en un archivo CSV llamado `jobs.csv` en el
directorio actual. Adapta las reglas de extracción en la clase `JobSpider`
según la estructura de la web objetivo.
"""

from __future__ import annotations

import argparse
import csv
import logging
from typing import Iterable, Dict, Any

try:
    import scrapy
    from scrapy.crawler import CrawlerProcess
except ImportError:
    scrapy = None  # Scrapy no está instalado

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None  # BeautifulSoup no está instalado

logger = logging.getLogger(__name__)


def extract_job_details(html: str) -> Dict[str, Any]:
    """Procesa el HTML de una oferta y extrae datos clave.

    En este ejemplo se utiliza BeautifulSoup para parsear el HTML. Según la
    estructura de la página, se debe ajustar la lógica de extracción.
    """
    if BeautifulSoup is None:
        logger.warning("beautifulsoup4 no está instalado; devolviendo metadatos vacíos.")
        return {}
    soup = BeautifulSoup(html, "html.parser")
    title = soup.find("h1")
    description = soup.find("div", class_="description")
    return {
        "title": title.get_text(strip=True) if title else None,
        "description": description.get_text(strip=True) if description else None,
    }


if scrapy is not None:
    class JobSpider(scrapy.Spider):
        name = "job_spider"

        custom_settings = {
            "DOWNLOAD_DELAY": 1,
            "ROBOTSTXT_OBEY": True,
        }

        def __init__(self, start_urls: Iterable[str], allowed_domains: Iterable[str], *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.start_urls = list(start_urls)
            self.allowed_domains = list(allowed_domains)

        def parse(self, response):
            # Seleccionar enlaces a ofertas según la estructura de la página
            job_links = response.css("a.job-link::attr(href)").getall()
            for link in job_links:
                yield response.follow(link, callback=self.parse_job)

            # Seguir paginación si existe
            next_page = response.css("a.next-page::attr(href)").get()
            if next_page:
                yield response.follow(next_page, callback=self.parse)

        def parse_job(self, response):
            details = extract_job_details(response.text)
            job = {
                "url": response.url,
                **details,
            }
            yield job


def run_spider(url: str, domain: str) -> None:
    """Ejecuta el spider y almacena los resultados en jobs.csv."""
    if scrapy is None:
        logger.error("Scrapy no está instalado.")
        return
    process = CrawlerProcess(settings={"FEEDS": {"jobs.csv": {"format": "csv"}}})
    process.crawl(JobSpider, start_urls=[url], allowed_domains=[domain])
    process.start()


def main():
    parser = argparse.ArgumentParser(description="Escanea vacantes de un competidor y guarda la información.")
    parser.add_argument("--url", required=True, help="URL inicial de la lista de trabajos del competidor")
    parser.add_argument("--domain", required=True, help="Dominio permitido para el crawler (p.ej. ejemplo.com)")
    args = parser.parse_args()
    run_spider(args.url, args.domain)


if __name__ == "__main__":
    main()
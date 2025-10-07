# Recruitment Platform Modules

Este repositorio contiene una colección de módulos pensados para innovar en el proceso de reclutamiento y gestión de talento. Cada módulo está diseñado de forma desacoplada y puede evolucionar de manera independiente. A continuación se describe el propósito de cada componente y se incluye un breve esquema del código para arrancar el proyecto.

## Estructura

```
.
├── autoshortlist/
│   ├── __init__.py
│   └── main.py
├── cv_optimizer/
│   ├── __init__.py
│   └── main.py
├── portfolio_builder/
│   ├── __init__.py
│   └── main.py
├── recruitment_analytics/
│   ├── __init__.py
│   └── main.py
├── competitor_talent_scanner/
│   ├── __init__.py
│   └── main.py
├── feedback_ai/
│   ├── __init__.py
│   └── main.py
├── transparent_tracker/
│   ├── __init__.py
│   └── main.py
├── README.md
└── requirements.txt
```
# Recruitment Platform Modules

Este repositorio contiene una colección de módulos pensados para innovar en el proceso de reclutamiento y gestión de talento. Cada módulo está diseñado de forma desacoplada y puede evolucionar de manera independiente. A continuación se describe el propósito de cada componente y se incluye un breve esquema del código para arrancar el proyecto.

## Estructura

```
.
├── autoshortlist/
│   ├── __init__.py
│   └── main.py
├── cv_optimizer/
│   ├── __init__.py
│   └── main.py
├── portfolio_builder/
│   ├── __init__.py
│   └── main.py
├── recruitment_analytics/
│   ├── __init__.py
│   └── main.py
├── competitor_talent_scanner/
│   ├── __init__.py
│   └── main.py
├── feedback_ai/
│   ├── __init__.py
│   └── main.py
├── transparent_tracker/
│   ├── __init__.py
│   └── main.py
├── README.md
└── requirements.txt
```
# Recruitment Platform Modules

Este repositorio contiene una colección de módulos pensados para innovar en el proceso de reclutamiento y gestión de talento. Cada módulo se encuentra desacoplado y puede evolucionar de manera independiente. A continuación se describe el propósito de cada componente y se incluye un breve esquema del código para arrancar el proyecto.
```
.
├── autoshortlist/
│   ├── __init__.py
│   └── main.py
├── cv_optimizer/
│   ├── __init__.py
│   └── main.py
├── portfolio_builder/
│   ├── __init__.py
│   └── main.py
├── recruitment_analytics/
│   ├── __init__.py
│   └── main.py
├── competitor_talent_scanner/
│   ├── __init__.py
│   └── main.py
├── feedback_ai/
│   ├── __init__.py
│   └── main.py
├── transparent_tracker/
│   ├── __init__.py
│   └── main.py
├── README.md
└── requirements.txt
```

│   └── main.py
├── competitor_talent_scanner/
│   ├\n```
.
├── autoshortlist/
│   ├── __init__.py
│   └── main.py
├── cv_optimizer/
│   ├── __init__.py
│   └── main.py
├── portfolio_builder/
│   ├── __init__.py
│   └── main.py
├── recruitment_analytics/
│   ├── __init__.py
│   └── main.py
├── competitor_talent_scanner/
│   ├── __init__.py
│   └── main.py
├── feedback_ai/
│   ├── __init__.py
│   └── main.py
├── transparent_tracker/
│   ├── __init__.py
│   └── main.py
├── README.md
└── requirements.txt
```
─ __init__.py
│   └── main.py
├── feedback_ai/
│   ├── __init__.py
│   └── main.py
├── transparent_tracker/
│   ├── __init__.py
│   └── main.py
└── requirements.txt
```

Cada subdirectorio define un módulo independiente que puede ejecutarse como una aplicación Python. Para ejecutar las dependencias es recomendable crear un entorno virtual e instalar los paquetes que aparecen en el fichero `requirements.txt`.

## Módulos

### 🧠 AutoShortlist

Filtra candidatos automáticamente utilizando habilidades, experiencia y datos de fuentes externas como GitHub o LinkedIn. Utiliza **FastAPI** para exponer un servicio HTTP y **spaCy** junto con **scikit‑learn** para el análisis semántico y la clasificación.

### 📄 CV Optimizer

Mejora y adapta el CV de los candidatos según la oferta, generando versiones compatibles con sistemas de seguimiento de candidatos (ATS). Se apoya en la API de OpenAI para resumir y reescribir contenido, y en un parser de PDF para extraer la información del currículum.

### 💼 Portfolio Builder

Genera automáticamente un portafolio web con los proyectos más relevantes del candidato extraídos de GitHub. Este módulo está diseñado con **Flask** para su sencillez, pero podría migrarse a Django en entornos más complejos.

### 📊 Recruitment Analytics

Panel de control con métricas clave del proceso de reclutamiento (tiempo de contratación, fuentes de talento efectivas, etc.) implementado con **Dash/Plotly** y consultas a una base de datos PostgreSQL. Se incluyen ejemplos con datos ficticios para ilustrar su funcionamiento.

### 🔍 Competitor Talent Scanner

Rastrea vacantes públicas de competidores para detectar tendencias del mercado y habilidades emergentes. Emplea **Scrapy** y **BeautifulSoup** para la extracción web y **spaCy** para el análisis de texto.

### 💬 Feedback AI

Genera respuestas personalizadas y empáticas para candidatos no seleccionados utilizando modelos de lenguaje (LLM) como OpenAI. Incluye un analizador de tono para ajustar la redacción y garantizar un trato respetuoso.

### 🧭 Transparent Tracker

Permite a los candidatos consultar en tiempo real el estado de su proceso de selección. Se implementa como un servicio **Django REST** con notificaciones vía WebSocket (por ejemplo, con **Django Channels**) y una interfaz básica en React o Vue.

## Uso

1. Clona este repositorio y crea un entorno virtual:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Navega al módulo que quieras ejecutar. Por ejemplo, para arrancar `autoshortlist`:

   ```bash
   cd autoshortlist
   uvicorn main:app --reload
   ```

3. Adapta cada módulo a tus necesidades. El código aquí presente es un esqueleto que sirve como punto de partida.

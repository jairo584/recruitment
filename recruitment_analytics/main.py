"""
Recruitment Analytics
====================

Aplicación de ejemplo para visualizar estadísticas del proceso de reclutamiento.
Se construye con Dash/Plotly y Pandas, y utiliza datos ficticios para ilustrar
el tipo de métricas que pueden seguirse: tiempo de contratación, origen de
candidatos, conversión entre etapas, etc. En un entorno real, los datos se
consultarían desde una base de datos PostgreSQL mediante un ORM o Pandas.

Uso:
    python recruitment_analytics/main.py

Luego abre http://127.0.0.1:8050 en tu navegador.
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, dash_table


def generate_sample_data() -> pd.DataFrame:
    """Genera un conjunto de datos ficticio para demostración."""
    data = {
        "candidate_id": range(1, 51),
        "source": ["LinkedIn", "Referral", "GitHub", "Indeed", "Website"] * 10,
        "stage": ["Applied", "Interview", "Offer", "Hired"] * 12 + ["Rejected", "Interview"] * 1,
        "days_to_hire": [15, 22, 30, 45, 10] * 10,
        "date_applied": pd.date_range(start="2025-01-01", periods=50, freq="D"),
    }
    df = pd.DataFrame(data)
    return df


def create_dash_app(df: pd.DataFrame) -> Dash:
    """Crea la aplicación Dash para mostrar los gráficos."""
    app = Dash(__name__)
    app.title = "Recruitment Analytics Dashboard"

    # Métrica: tiempo medio de contratación por fuente
    df_hired = df[df["stage"] == "Hired"]
    avg_time_by_source = df_hired.groupby("source")["days_to_hire"].mean().reset_index()
    fig_time = px.bar(avg_time_by_source, x="source", y="days_to_hire", title="Tiempo medio de contratación por fuente")

    # Métrica: número de candidatos por etapa
    stage_counts = df["stage"].value_counts().reset_index()
    stage_counts.columns = ["stage", "count"]
    fig_stage = px.pie(stage_counts, values="count", names="stage", title="Distribución de candidatos por etapa")

    # Métrica: candidatos por fecha de aplicación
    df_applied = df.groupby(df["date_applied"].dt.to_period("M")).size().reset_index(name="count")
    df_applied["date_applied"] = df_applied["date_applied"].dt.to_timestamp()
    fig_trend = px.line(df_applied, x="date_applied", y="count", title="Tendencia de aplicaciones mensuales")

    app.layout = html.Div([
        html.H1("Recruitment Analytics", style={"textAlign": "center"}),
        dcc.Graph(figure=fig_time),
        dcc.Graph(figure=fig_stage),
        dcc.Graph(figure=fig_trend),
        html.H2("Datos brutos"),
        dash_table.DataTable(
            data=df.to_dict("records"),
            columns=[{"name": col, "id": col} for col in df.columns],
            page_size=10,
            style_table={"overflowX": "auto"},
        ),
    ], style={"margin": "2rem"})

    return app


def main():
    df = generate_sample_data()
    app = create_dash_app(df)
    # Ejecutar el servidor Dash
    app.run(debug=True)


if __name__ == "__main__":
    main()
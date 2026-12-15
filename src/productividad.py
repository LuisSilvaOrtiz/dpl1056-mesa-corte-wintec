
"""Indicadores de productividad de Mesa de Corte Wintec."""

import pandas as pd
import numpy as np


OPERARIOS = 3
POTENCIA_KW = 15


def calcular_productividad(
    activaciones,
    operarios=OPERARIOS,
    potencia_kw=POTENCIA_KW,
):
    """Calcula indicadores diarios, mensuales y globales."""

    if activaciones.empty:
        raise ValueError("No existen activaciones para analizar")

    if operarios <= 0 or potencia_kw <= 0:
        raise ValueError("Parametros operacionales invalidos")

    # Productividad diaria.
    diario = activaciones.groupby("dia").agg(
        planchas=("fecha", "size"),
        horas=("horas", "sum"),
    )

    diario["mes"] = (
        diario.index.to_period("M").astype(str)
    )

    diario["rendimiento"] = (
        diario["planchas"]
        / diario["horas"].replace(0, np.nan)
    )

    # Productividad mensual.
    mensual = diario.groupby("mes").agg(
        planchas=("planchas", "sum"),
        horas=("horas", "sum"),
        dias=("planchas", "size"),
    )

    mensual["rendimiento"] = (
        mensual["planchas"]
        / mensual["horas"].replace(0, np.nan)
    )

    mensual["hh"] = mensual["horas"] * operarios

    mensual["kwh"] = mensual["horas"] * potencia_kw

    mensual["kwh_plancha"] = (
        mensual["kwh"] / mensual["planchas"]
    )

    # Indicadores globales.
    total_planchas = int(mensual["planchas"].sum())
    total_horas = float(mensual["horas"].sum())

    if total_horas <= 0:
        raise ValueError("No existen horas operativas validas")

    jornadas_validas = diario[diario["horas"].gt(0)]

    resumen = {
        "planchas_estimadas": total_planchas,
        "horas_operativas": round(total_horas, 4),
        "jornadas": len(diario),
        "productividad_global": round(
            total_planchas / total_horas, 4
        ),
      "correlacion_horas_planchas": (
    float(
        jornadas_validas["horas"].corr(
            jornadas_validas["planchas"]
        )
    )
    if len(jornadas_validas) >= 2
    and jornadas_validas["horas"].nunique() > 1
    and jornadas_validas["planchas"].nunique() > 1
    else None
),
    }

    # Validar consistencia de las agregaciones.
    if total_planchas != len(activaciones):
        raise ValueError("Inconsistencia en total de planchas")

    if not np.isclose(
        total_horas, activaciones["horas"].sum()
    ):
        raise ValueError("Inconsistencia en horas operativas")

    return diario, mensual, resumen

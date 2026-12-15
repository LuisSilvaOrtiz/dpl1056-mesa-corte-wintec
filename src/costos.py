
"""Costos operacionales de Mesa de Corte Wintec."""

import pandas as pd
import numpy as np


SUELDO_USD = 900
HORAS_MES = 182
OPERARIOS = 3
POTENCIA_KW = 15


def calcular_costos(
    mensual,
    fuentes,
    sueldo_usd=SUELDO_USD,
    horas_mes=HORAS_MES,
    operarios=OPERARIOS,
    potencia_kw=POTENCIA_KW,
):
    """Calcula costos laborales y energeticos referenciales."""

    parametros = [
        sueldo_usd,
        horas_mes,
        operarios,
        potencia_kw,
    ]

    if not all(np.isfinite(x) and x > 0 for x in parametros):
        raise ValueError("Parametros de costos invalidos")

    costos = mensual.reset_index().rename(
        columns={"mes": "Mes"}
    ).copy()

    if costos.empty:
        raise ValueError("No existen datos mensuales")

    if costos["planchas"].le(0).any():
        raise ValueError("Produccion mensual invalida")

    dolar = fuentes["dolar"].set_index(
        "Mes"
    )["Dolar_promedio"]

    energia = fuentes["energia"].set_index(
        "Mes"
    )["Precio_kWh"]

    costos["Dolar_promedio"] = costos["Mes"].map(dolar)

    costos["Precio_kWh"] = costos["Mes"].map(energia)

    if costos["Dolar_promedio"].isna().any():
        raise ValueError("Cobertura incompleta del dolar")

    if costos["Dolar_promedio"].le(0).any():
        raise ValueError("Tipo de cambio invalido")

    # Costo laboral por hora-hombre.
    costos["Costo_HH"] = (
        sueldo_usd
        * costos["Dolar_promedio"]
        / horas_mes
    )

    costos["Horas_hombre"] = (
        costos["horas"] * operarios
    )

    costos["Costo_mano_obra"] = (
        costos["Costo_HH"]
        * costos["Horas_hombre"]
    )

    # Consumo y costo energetico estimado.
    costos["Consumo_kWh"] = (
        costos["horas"] * potencia_kw
    )

    costos["Costo_energia"] = (
        costos["Consumo_kWh"]
        * costos["Precio_kWh"]
    )

    # Costos unitarios.
    costos["MO_por_plancha"] = (
        costos["Costo_mano_obra"]
        / costos["planchas"]
    )

    costos["Energia_por_plancha"] = (
        costos["Costo_energia"]
        / costos["planchas"]
    )

    costos["Costo_por_plancha"] = (
        costos["MO_por_plancha"]
        + costos["Energia_por_plancha"]
    )

    # Mayo se excluye del analisis energetico.
    costos_completos = costos[
        costos["Mes"].between("2026-06", "2026-11")
    ].copy()

    meses_esperados = set(
        pd.period_range(
            "2026-06", "2026-11", freq="M"
        ).astype(str)
    )

    if set(costos_completos["Mes"]) != meses_esperados:
        raise ValueError("Cobertura mensual incompleta")

    if costos_completos["Precio_kWh"].isna().any():
        raise ValueError("Faltan precios energeticos")

    if costos_completos["Precio_kWh"].le(0).any():
        raise ValueError("Precio energetico invalido")

    if not np.isfinite(
        costos_completos["Costo_por_plancha"]
    ).all():
        raise ValueError("Costos unitarios invalidos")

    return costos, costos_completos

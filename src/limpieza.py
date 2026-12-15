
"""Limpieza de registros industriales de Mesa de Corte Wintec."""

import pandas as pd


MAX_PAUSA = 30

CLAVES_DUPLICADOS = [
    "fecha",
    "Address",
    "Pre Value",
    "Change Value",
]


def limpiar_registros(datos, max_pausa=MAX_PAUSA):
    """Filtra, depura y calcula tiempos operativos."""

    datos = datos.copy()

    calidad = {
        "registros_originales": len(datos),
        "fechas_invalidas": int(datos["fecha"].isna().sum()),
    }

    # Seleccionar eventos de la mesa de corte.
    hab = datos[datos["Address"].eq("HAB_CORTES")].copy()

    calidad["eventos_hab_cortes"] = len(hab)

    # Seleccionar activaciones validas de 0 a 1.
    activaciones = hab[
        hab["Pre Value"].eq("0")
        & hab["Change Value"].eq("1")
        & hab["fecha"].notna()
    ].copy()

    calidad["activaciones_originales"] = len(activaciones)

    # Identificar y eliminar registros duplicados.
    calidad["duplicados"] = int(
        activaciones.duplicated(CLAVES_DUPLICADOS).sum()
    )

    activaciones = (
        activaciones
        .drop_duplicates(CLAVES_DUPLICADOS)
        .sort_values("fecha")
        .reset_index(drop=True)
    )

    if activaciones.empty:
        raise ValueError("No existen activaciones validas")

    # Agrupar los eventos por jornada.
    activaciones["dia"] = activaciones["fecha"].dt.normalize()

    activaciones["mes"] = (
        activaciones["fecha"]
        .dt.to_period("M")
        .astype(str)
    )

    # Calcular intervalos entre activaciones.
    activaciones["minutos"] = (
        activaciones.groupby("dia")["fecha"]
        .diff()
        .dt.total_seconds()
        / 60
    )

    # Excluir pausas superiores al limite operativo.
    calidad["pausas_excluidas"] = int(
        activaciones["minutos"].gt(max_pausa).sum()
    )

    activaciones["horas"] = (
        activaciones["minutos"]
        .where(
            activaciones["minutos"].between(0, max_pausa),
            0
        )
        / 60
    )

    calidad["activaciones_dep uradas".replace(" ", "")] = len(activaciones)

    calidad["jornadas"] = int(
        activaciones["dia"].nunique()
    )

    calidad["horas_operativas"] = round(
        float(activaciones["horas"].sum()),
        4
    )

    return activaciones, calidad

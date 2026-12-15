
"""Pruebas automatizadas de calidad de datos."""

import pandas as pd
import numpy as np
import pytest

from src.adquisicion import cargar_fuentes_externas
from src.limpieza import limpiar_registros


def datos_sinteticos():

    return pd.DataFrame({
        "fecha": pd.to_datetime([
            "2026-06-01 08:00:00",
            "2026-06-01 08:10:00",
            "2026-06-01 08:10:00",
            "2026-06-01 09:00:00",
            "2026-06-01 09:10:00",
        ]),
        "Address": ["HAB_CORTES"] * 5,
        "Pre Value": ["0"] * 5,
        "Change Value": ["1"] * 5,
    })


def test_eliminacion_duplicados():

    act, calidad = limpiar_registros(
        datos_sinteticos()
    )

    assert calidad["duplicados"] == 1
    assert len(act) == 4


def test_exclusion_pausas():

    act, calidad = limpiar_registros(
        datos_sinteticos()
    )

    assert calidad["pausas_excluidas"] == 1
    assert np.isclose(act["horas"].sum(), 20 / 60)


def test_fechas_invalidas():

    datos = datos_sinteticos()
    datos.loc[0, "fecha"] = pd.NaT

    act, calidad = limpiar_registros(datos)

    assert calidad["fechas_invalidas"] == 1
    assert act["fecha"].notna().all()


def test_sin_activaciones_validas():

    datos = datos_sinteticos()
    datos["Address"] = "OTRO_EVENTO"

    with pytest.raises(ValueError):
        limpiar_registros(datos)


def test_fuentes_externas():

    fuentes = cargar_fuentes_externas()

    assert len(fuentes["wdi"]) == 55
    assert len(fuentes["dolar"]) == 7
    assert len(fuentes["energia"]) == 6


def test_fuentes_sin_nulos():

    fuentes = cargar_fuentes_externas()

    for datos in fuentes.values():
        assert not datos.isna().any().any()


def test_fuentes_sin_duplicados():

    fuentes = cargar_fuentes_externas()

    assert not fuentes["wdi"].duplicated(
        ["pais", "anio"]
    ).any()

    assert not fuentes["dolar"].duplicated(
        ["Mes"]
    ).any()

    assert not fuentes["energia"].duplicated(
        ["Mes"]
    ).any()


def test_exclusion_energetica_mayo():

    fuentes = cargar_fuentes_externas()

    meses = fuentes["energia"]["Mes"]

    assert "2026-05" not in meses.values
    assert "2026-06" in meses.values
    assert "2026-11" in meses.values

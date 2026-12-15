
"""Pruebas automatizadas de productividad."""

import pandas as pd
import pytest

from src.limpieza import limpiar_registros
from src.productividad import calcular_productividad


@pytest.fixture
def activaciones():

    datos = pd.DataFrame({
        "fecha": pd.to_datetime([
            "2026-06-01 08:00:00",
            "2026-06-01 08:10:00",
            "2026-06-01 08:20:00",
            "2026-06-01 08:30:00",
        ]),
        "Address": ["HAB_CORTES"] * 4,
        "Pre Value": ["0"] * 4,
        "Change Value": ["1"] * 4,
    })

    act, _ = limpiar_registros(datos)

    return act


def test_total_planchas(activaciones):

    diario, mensual, resumen = calcular_productividad(
        activaciones
    )

    assert resumen["planchas_estimadas"] == 4
    assert mensual["planchas"].sum() == 4
    assert diario["planchas"].sum() == 4


def test_horas_operativas(activaciones):

    _, _, resumen = calcular_productividad(
        activaciones
    )

    assert resumen["horas_operativas"] == pytest.approx(0.5)


def test_rendimiento(activaciones):

    _, _, resumen = calcular_productividad(
        activaciones
    )

    assert resumen["productividad_global"] == pytest.approx(8)


def test_horas_hombre(activaciones):

    _, mensual, _ = calcular_productividad(
        activaciones,
        operarios=3,
    )

    assert mensual["hh"].sum() == pytest.approx(1.5)


def test_consumo_energetico(activaciones):

    _, mensual, _ = calcular_productividad(
        activaciones,
        potencia_kw=15,
    )

    assert mensual["kwh"].sum() == pytest.approx(7.5)


def test_cantidad_jornadas(activaciones):

    _, _, resumen = calcular_productividad(
        activaciones
    )

    assert resumen["jornadas"] == 1


def test_parametros_invalidos(activaciones):

    with pytest.raises(ValueError):

        calcular_productividad(
            activaciones,
            operarios=0,
        )

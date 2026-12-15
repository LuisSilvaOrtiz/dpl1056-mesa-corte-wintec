
"""Pruebas automatizadas de costos operacionales."""

import pandas as pd
import pytest

from src.costos import calcular_costos


@pytest.fixture
def datos_costos():

    meses = pd.period_range(
        "2026-05", "2026-11", freq="M"
    ).astype(str)

    mensual = pd.DataFrame({
        "planchas": [1000] * 7,
        "horas": [100.0] * 7,
    }, index=pd.Index(meses, name="mes"))

    fuentes = {
        "dolar": pd.DataFrame({
            "Mes": meses,
            "Dolar_promedio": [1000.0] * 7,
        }),

        "energia": pd.DataFrame({
            "Mes": meses[1:],
            "Precio_kWh": [100.0] * 6,
        }),
    }

    return mensual, fuentes


def test_costo_mano_obra(datos_costos):

    mensual, fuentes = datos_costos

    _, completos = calcular_costos(
        mensual, fuentes
    )

    esperado = (
        900 * 1000 / 182
    ) * 100 * 3 / 1000

    assert completos.iloc[0][
        "MO_por_plancha"
    ] == pytest.approx(esperado)


def test_costo_energia(datos_costos):

    mensual, fuentes = datos_costos

    _, completos = calcular_costos(
        mensual, fuentes
    )

    assert completos.iloc[0][
        "Energia_por_plancha"
    ] == pytest.approx(150.0)


def test_costo_total(datos_costos):

    mensual, fuentes = datos_costos

    _, completos = calcular_costos(
        mensual, fuentes
    )

    esperado = 1633.5164835164835

    assert completos.iloc[0][
        "Costo_por_plancha"
    ] == pytest.approx(esperado)


def test_exclusion_mayo(datos_costos):

    mensual, fuentes = datos_costos

    todos, completos = calcular_costos(
        mensual, fuentes
    )

    assert len(todos) == 7
    assert len(completos) == 6
    assert "2026-05" not in completos["Mes"].values


def test_sueldo_invalido(datos_costos):

    mensual, fuentes = datos_costos

    with pytest.raises(ValueError):
        calcular_costos(
            mensual, fuentes,
            sueldo_usd=0
        )


def test_dolar_faltante(datos_costos):

    mensual, fuentes = datos_costos

    fuentes["dolar"] = fuentes["dolar"].iloc[:-1]

    with pytest.raises(ValueError):
        calcular_costos(mensual, fuentes)


def test_energia_faltante(datos_costos):

    mensual, fuentes = datos_costos

    fuentes["energia"] = fuentes["energia"].iloc[:-1]

    with pytest.raises(ValueError):
        calcular_costos(mensual, fuentes)


def test_produccion_invalida(datos_costos):

    mensual, fuentes = datos_costos

    mensual.iloc[0, 0] = 0

    with pytest.raises(ValueError):
        calcular_costos(mensual, fuentes)

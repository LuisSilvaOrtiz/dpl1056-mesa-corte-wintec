
"""Prueba integral del pipeline con datos sinteticos."""

import json
import pandas as pd
import pytest

from src.pipeline import ejecutar_pipeline


def test_pipeline_integral(tmp_path):

    datos = tmp_path / "data"
    salida = tmp_path / "outputs"

    datos.mkdir()

    registros = []

    # Generar datos sinteticos de mayo a noviembre.
    for mes in range(5, 12):

        for i in range(mes):

            fecha = pd.Timestamp(
                year=2026,
                month=mes,
                day=1,
                hour=8,
            ) + pd.Timedelta(minutes=i * 10)

            registros.append({
                "Date": fecha.strftime("%m/%d/%Y"),
                "Time": fecha.strftime("%H:%M:%S"),
                "Address": "HAB_CORTES",
                "Pre Value": "0",
                "Change Value": "1",
            })

    tabla = pd.DataFrame(registros)

    # Distribuir los registros en cinco archivos HOP.
    for i in range(5):

        bloque = tabla.iloc[i::5]

        bloque.to_csv(
            datos / f"HOP{i + 1:04d}.csv",
            sep="\t",
            encoding="utf-16",
            index=False,
        )

    # Ejecutar el pipeline completo.
    resumen = ejecutar_pipeline(
        directorio_datos=datos,
        directorio_salida=salida,
    )

    # Validar indicadores sinteticos.
    assert resumen["planchas_estimadas"] == 56
    assert resumen["jornadas"] == 7
    assert resumen["horas_operativas"] == pytest.approx(
        8.1667
    )

    # Validar archivos generados.
    archivos = [
        "productividad_diaria.csv",
        "productividad_mensual.csv",
        "costos_operacionales.csv",
        "calidad_datos.json",
        "resumen_indicadores.json",
    ]

    for nombre in archivos:

        ruta = salida / nombre

        assert ruta.exists()
        assert ruta.stat().st_size > 0

    # Validar graficos.
    graficos = list(
        (salida / "figures").glob("*.png")
    )

    assert len(graficos) == 5

    for grafico in graficos:
        assert grafico.stat().st_size > 0

    # Validar reporte JSON.
    calidad = json.loads(
        (salida / "calidad_datos.json")
        .read_text(encoding="utf-8")
    )

    assert calidad["registros_originales"] == 56
    assert calidad["fechas_invalidas"] == 0
    assert calidad["duplicados"] == 0

    # Validar costos mensuales.
    costos = pd.read_csv(
        salida / "costos_operacionales.csv"
    )

    assert len(costos) == 7

    completos = costos[
        costos["Mes"] != "2026-05"
    ]

    assert completos[
        "Costo_por_plancha"
    ].notna().all()

    assert completos[
        "Costo_por_plancha"
    ].gt(0).all()


"""Pipeline principal del Proyecto Integrador Wintec."""

import argparse
import json
import time
from pathlib import Path

from .adquisicion import (
    cargar_hop,
    cargar_fuentes_externas,
)

from .limpieza import limpiar_registros
from .productividad import calcular_productividad
from .costos import calcular_costos
from .visualizaciones import generar_graficos


def ejecutar_pipeline(
    directorio_datos="data",
    directorio_salida="outputs",
):
    """Ejecuta el procesamiento completo."""

    inicio = time.perf_counter()

    salida = Path(directorio_salida)
    salida.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("PROYECTO INTEGRADOR - MESA DE CORTE WINTEC")
    print("Grupo 05 - DPL1056")
    print("=" * 60)

    # ETAPA 1: Adquisicion.
    print("\n[1/6] Adquisicion de datos")

    datos = cargar_hop(directorio_datos)
    fuentes = cargar_fuentes_externas()

    # ETAPA 2: Limpieza.
    print("\n[2/6] Limpieza y depuracion")

    activaciones, calidad = limpiar_registros(datos)

    print("Activaciones:", len(activaciones))

    # ETAPA 3: Productividad.
    print("\n[3/6] Calculo de productividad")

    diario, mensual, resumen = calcular_productividad(
        activaciones
    )

    # ETAPA 4: Costos.
    print("\n[4/6] Calculo de costos operacionales")

    costos, completos = calcular_costos(
        mensual, fuentes
    )

    # ETAPA 5: Visualizaciones.
    print("\n[5/6] Generacion de graficos")

    graficos = generar_graficos(
        diario,
        mensual,
        completos,
        salida / "figures",
    )

    # ETAPA 6: Exportacion.
    print("\n[6/6] Exportacion de resultados")

    diario.to_csv(
        salida / "productividad_diaria.csv",
        encoding="utf-8-sig",
    )

    mensual.to_csv(
        salida / "productividad_mensual.csv",
        encoding="utf-8-sig",
    )

    costos.to_csv(
        salida / "costos_operacionales.csv",
        index=False,
        encoding="utf-8-sig",
    )

    with open(
        salida / "calidad_datos.json",
        "w",
        encoding="utf-8",
    ) as archivo:
        json.dump(
            calidad,
            archivo,
            indent=4,
            ensure_ascii=False,
            allow_nan=False,
        )

    with open(
        salida / "resumen_indicadores.json",
        "w",
        encoding="utf-8",
    ) as archivo:
        json.dump(
            resumen,
            archivo,
            indent=4,
            ensure_ascii=False,
            allow_nan=False,
        )

    duracion = time.perf_counter() - inicio

    print("\n" + "=" * 60)
    print("PIPELINE EJECUTADO CORRECTAMENTE")
    print("=" * 60)

    print("Registros:", calidad["registros_originales"])

    print("Planchas:", resumen["planchas_estimadas"])

    print("Horas:", resumen["horas_operativas"])

    print("Jornadas:", resumen["jornadas"])

    print(
        "Productividad:",
        resumen["productividad_global"],
    )

    print("Graficos generados:", len(graficos))

    print(f"Tiempo de ejecucion: {duracion:.2f} segundos")

    print("Resultados:", salida.resolve())

    return resumen


def main():

    parser = argparse.ArgumentParser(
        description="Pipeline Mesa de Corte Wintec"
    )

    parser.add_argument(
        "--datos",
        default="data",
        help="Directorio de archivos HOP",
    )

    parser.add_argument(
        "--salida",
        default="outputs",
        help="Directorio de resultados",
    )

    args = parser.parse_args()

    ejecutar_pipeline(
        args.datos,
        args.salida,
    )


if __name__ == "__main__":
    main()

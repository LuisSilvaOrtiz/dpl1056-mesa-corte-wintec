
"""Generador reproducible de datos industriales sinteticos."""

from pathlib import Path
import argparse
import pandas as pd
import numpy as np


def generar_datos_sinteticos(
    directorio="outputs/demo/data",
    semilla=42,
):

    destino = Path(directorio)
    destino.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(semilla)

    registros = []

    for mes in range(5, 12):

        for dia in range(1, 21):

            cantidad = int(rng.integers(80, 180))

            fecha = pd.Timestamp(
                year=2026,
                month=mes,
                day=dia,
                hour=8,
            )

            for i in range(cantidad):

                registros.append({
                    "Date": fecha.strftime("%m/%d/%Y"),
                    "Time": fecha.strftime("%H:%M:%S"),
                    "Address": "HAB_CORTES",
                    "Pre Value": "0",
                    "Change Value": "1",
                })

                fecha += pd.Timedelta(
                    seconds=int(rng.integers(90, 300))
                )

    tabla = pd.DataFrame(registros)

    for i in range(5):

        ruta = destino / f"HOP{i + 1:04d}.csv"

        bloque = tabla.iloc[i::5]

        bloque.to_csv(
            ruta,
            sep="\t",
            encoding="utf-16",
            index=False,
        )

        print(f"{ruta.name}: {len(bloque)} registros")

    print("DATOS SINTETICOS GENERADOS")
    print("Total registros:", len(tabla))
    print("Semilla:", semilla)
    print("Directorio:", destino.resolve())

    return destino


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Generador de datos sinteticos"
    )

    parser.add_argument(
        "--salida",
        default="outputs/demo/data",
    )

    parser.add_argument(
        "--semilla",
        type=int,
        default=42,
    )

    args = parser.parse_args()

    generar_datos_sinteticos(
        args.salida,
        args.semilla,
    )

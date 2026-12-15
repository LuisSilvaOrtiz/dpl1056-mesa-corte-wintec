
"""Adquisicion de datos del proyecto Mesa de Corte Wintec."""

from pathlib import Path
import pandas as pd

from .respaldos import cargar_respaldo


COLUMNAS_REQUERIDAS = {
    "Date",
    "Time",
    "Address",
    "Pre Value",
    "Change Value",
}


def leer_hop(ruta):
    """Carga un archivo industrial HOP."""

    ruta = Path(ruta)

    datos = pd.read_csv(
        ruta,
        sep="\t",
        encoding="utf-16",
        dtype=str,
        index_col=False,
        engine="python",
    )

    datos.columns = datos.columns.str.strip()

    faltantes = COLUMNAS_REQUERIDAS - set(datos.columns)

    if faltantes:
        raise ValueError(
            f"{ruta.name}: faltan columnas {faltantes}"
        )

    for columna in datos.columns:
        datos[columna] = (
            datos[columna]
            .str.replace("\x00", "", regex=False)
            .str.strip()
        )

    datos["archivo"] = ruta.name

    datos["fecha"] = pd.to_datetime(
        datos["Date"] + " " + datos["Time"],
        format="%m/%d/%Y %H:%M:%S",
        errors="coerce",
    )

    return datos


def cargar_hop(directorio="data", cantidad_esperada=5):
    """Consolida los archivos industriales disponibles."""

    directorio = Path(directorio)
    archivos = sorted(directorio.glob("HOP*.csv"))

    if not archivos:
        raise FileNotFoundError(
            f"No se encontraron archivos HOP en {directorio}"
        )

    if len(archivos) != cantidad_esperada:
        raise ValueError(
            f"Se esperaban {cantidad_esperada} archivos; "
            f"se encontraron {len(archivos)}"
        )

    bloques = []

    for archivo in archivos:
        datos = leer_hop(archivo)

        print(f"{archivo.name}: {len(datos):,} registros")

        bloques.append(datos)

    resultado = pd.concat(
        bloques,
        ignore_index=True,
    )

    print(f"Total consolidado: {len(resultado):,}")

    return resultado


def cargar_fuentes_externas():
    """Recupera los respaldos de fuentes externas."""

    return {
        "wdi": cargar_respaldo("wdi"),
        "dolar": cargar_respaldo("dolar"),
        "energia": cargar_respaldo("energia"),
    }

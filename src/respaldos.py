
from pathlib import Path

import pandas as pd

BASE_URL = (
    "https://raw.githubusercontent.com/"
    "LuisSilvaOrtiz/dpl1056-mesa-corte-wintec/"
    "v1.0.0/data/"
)

CONFIG = {
    "wdi": {
        "archivo": "wdi_respaldo.csv",
        "columnas": ["pais", "anio", "valor"],
        "claves": ["pais", "anio"],
        "registros": 55,
    },
    "dolar": {
        "archivo": "dolar_mensual.csv",
        "columnas": ["Mes", "Dolar_promedio"],
        "claves": ["Mes"],
        "registros": 7,
    },
    "energia": {
        "archivo": "energia_mensual.csv",
        "columnas": ["Mes", "Precio_kWh"],
        "claves": ["Mes"],
        "registros": 6,
    },
}


def cargar_respaldo(fuente):
    config = CONFIG[fuente]
    archivo = config["archivo"]

    ruta_base = Path(__file__).resolve().parent.parent
    ruta = ruta_base / "data" / archivo

    if ruta.exists():
        datos = pd.read_csv(ruta)
        origen = "CSV local"
    else:
        datos = pd.read_csv(BASE_URL + archivo)
        origen = "CSV GitHub v1.0.0"

    if not set(config["columnas"]).issubset(datos.columns):
        raise ValueError(f"{fuente}: columnas incorrectas")

    datos = datos[config["columnas"]].copy()

    if len(datos) != config["registros"]:
        raise ValueError(f"{fuente}: cantidad incorrecta")

    if datos.isna().any().any():
        raise ValueError(f"{fuente}: valores faltantes")

    if datos.duplicated(config["claves"]).any():
        raise ValueError(f"{fuente}: claves duplicadas")

    columna = config["columnas"][-1]
    datos[columna] = pd.to_numeric(
        datos[columna], errors="raise"
    )

    if fuente == "wdi":
        esperado = {
            (pais, anio)
            for pais in ["BRA", "CHL", "COL", "MEX", "PER"]
            for anio in range(2015, 2026)
        }
        recibido = set(zip(datos["pais"], datos["anio"]))
    else:
        inicio = "2026-05" if fuente == "dolar" else "2026-06"
        esperado = set(
            pd.period_range(inicio, "2026-11", freq="M")
            .astype(str)
        )
        recibido = set(datos["Mes"])

    if recibido != esperado:
        raise ValueError(f"{fuente}: cobertura incorrecta")

    print(f"{fuente}: {origen} - {len(datos)} registros")

    return datos

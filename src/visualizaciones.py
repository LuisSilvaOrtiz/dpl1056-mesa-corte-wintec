
"""Visualizaciones automaticas de Mesa de Corte Wintec."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


AZUL = "#0072B2"
GRIS = "#AAAAAA"
NARANJA = "#E69F00"
VERDE = "#009E73"


def generar_graficos(
    diario,
    mensual,
    costos,
    directorio="outputs/figures",
):
    """Genera y guarda figuras del analisis."""

    destino = Path(directorio)
    destino.mkdir(parents=True, exist_ok=True)

    archivos = []

    plt.rcParams.update({
        "figure.figsize": (11, 5),
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    def guardar(fig, nombre, fuente):
        fig.text(0.02, 0.01, fuente, fontsize=8)
        fig.tight_layout(rect=[0, 0.05, 1, 1])

        ruta = destino / nombre

        fig.savefig(
            ruta,
            dpi=180,
            bbox_inches="tight",
            facecolor="white",
        )

        plt.close(fig)
        archivos.append(str(ruta))

    # GRAFICO 1: Produccion mensual.
    fig, ax = plt.subplots()

    barras = ax.bar(
        mensual.index,
        mensual["planchas"],
        color=AZUL,
    )

    ax.bar_label(barras, padding=3)
    ax.set_title("Produccion mensual estimada")
    ax.set_xlabel("Mes")
    ax.set_ylabel("Planchas estimadas")
    ax.set_ylim(0, mensual["planchas"].max() * 1.15)

    guardar(fig, "01_produccion.png",
            "Fuente: registros HOP Wintec")

    # GRAFICO 2: Productividad mensual.
    fig, ax = plt.subplots()

    ax.plot(
        mensual.index,
        mensual["rendimiento"],
        marker="o",
        linewidth=2,
        color=AZUL,
    )

    ax.set_title("Evolucion de la productividad mensual")
    ax.set_xlabel("Mes")
    ax.set_ylabel("Planchas por hora")
    ax.grid(alpha=0.2)

    guardar(fig, "02_productividad.png",
            "Fuente: registros HOP Wintec")

    # GRAFICO 3: Horas y produccion diaria.
    fig, ax = plt.subplots()

    validos = diario[diario["horas"].gt(0)]

    ax.scatter(
        validos["horas"],
        validos["planchas"],
        color=AZUL,
        alpha=0.65,
    )

    r = validos["horas"].corr(validos["planchas"])

    ax.set_title(
        f"Horas operativas y produccion diaria (r={r:.3f})"
    )

    ax.set_xlabel("Horas operativas estimadas")
    ax.set_ylabel("Planchas estimadas")
    ax.grid(alpha=0.2)

    guardar(fig, "03_correlacion.png",
            "Fuente: registros HOP Wintec")

    # GRAFICO 4: Costos operacionales.
    fig, ax = plt.subplots()

    ax.bar(
        costos["Mes"],
        costos["MO_por_plancha"],
        color=AZUL,
        label="Mano de obra",
    )

    ax.bar(
        costos["Mes"],
        costos["Energia_por_plancha"],
        bottom=costos["MO_por_plancha"],
        color=NARANJA,
        label="Electricidad",
    )

    for i, valor in enumerate(costos["Costo_por_plancha"]):
        ax.text(
            i, valor + 10,
            f"${valor:.0f}",
            ha="center",
        )

    ax.set_ylim(
        0, costos["Costo_por_plancha"].max() * 1.15
    )

    ax.set_title("Costo operacional estimado por plancha")
    ax.set_ylabel("CLP por plancha")
    ax.set_xlabel("Mes")
    ax.legend()

    guardar(fig, "04_costos.png",
            "Fuente: Wintec, BCCh y CNE")

    # GRAFICO 5: Sensibilidad a la productividad.
    fig, ax = plt.subplots()

    variaciones = [-20, -10, 0, 10, 20]

    for _, fila in costos.iterrows():

        valores = [
            fila["Costo_por_plancha"] / (1 + v / 100)
            for v in variaciones
        ]

        ax.plot(
            variaciones,
            valores,
            marker="o",
            label=fila["Mes"],
        )

    ax.axvline(
        0,
        color=GRIS,
        linestyle="--",
    )

    ax.set_title(
        "Sensibilidad del costo a la productividad"
    )

    ax.set_xlabel("Variacion de productividad (%)")
    ax.set_ylabel("CLP por plancha")
    ax.legend()
    ax.grid(alpha=0.2)

    guardar(fig, "05_sensibilidad.png",
            "Fuente: modelo de costos Wintec; escenarios simulados")

    print("Graficos generados:", len(archivos))

    for archivo in archivos:
        print(archivo)

    return archivos

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from pathlib import Path

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)
RAIZ = Path(__file__).resolve().parent.parent


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def miles(x, pos):
    return f"{x:,.0f}"


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv(RAIZ / "data" / "ventas_diarias.csv")

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    dias_region = ventas["region"].value_counts()
    prop_region = ventas["region"].value_counts(normalize=True)
    dias_suc = ventas["sucursal"].value_counts()
    prop_suc = ventas["sucursal"].value_counts(normalize=True)

    print("Suma absolutas región:", dias_region.sum(), "relativas:", prop_region.sum())
    print("Suma absolutas sucursal:", dias_suc.sum(), "relativas:", prop_suc.sum())

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4))
    dias_region.plot(kind="bar", ax=ax, color=AZUL)
    ax.set_title("Días registrados por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)
    ax.tick_params(axis="x", rotation=0)
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4))
    dias_suc.sort_values().plot(kind="barh", ax=ax, color=AZUL)
    ax.set_title("Días registrados por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum()
    vol_suc = ventas.groupby("sucursal")["ventas"].sum()
    media_region = vol_region / dias_region
    media_suc = vol_suc / dias_suc

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4))
    vol_region.sort_values(ascending=False).plot(kind="bar", ax=ax, color=AZUL)
    ax.set_title("Volumen de ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(FuncFormatter(miles))
    ax.tick_params(axis="x", rotation=0)
    guardar(fig, "barras_volumen_region")

    fig, ax = plt.subplots(figsize=(7, 4))
    vol_suc.sort_values().plot(kind="barh", ax=ax, color=AZUL)
    ax.set_title("Volumen de ventas por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(left=0)
    ax.xaxis.set_major_formatter(FuncFormatter(miles))
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 5))
    dias_region.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
                     colors=[AZUL, ORO], textprops={"color": "white"})
    ax.set_ylabel("")
    ax.set_title("Proporción de días por región")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 5))
    vol_suc.sort_values(ascending=False).plot(kind="pie", ax=ax,
                                              autopct="%.1f%%", startangle=90)
    ax.set_ylabel("")
    ax.set_title("Participación en el volumen de ventas por sucursal")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
    print(pd.DataFrame({"días": dias_region, "prop": prop_region,
                        "ventas": vol_region, "media_diaria": media_region}))
    print(pd.DataFrame({"días": dias_suc, "prop": prop_suc,
                        "ventas": vol_suc, "media_diaria": media_suc}))

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
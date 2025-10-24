import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1 Leer los datos del CSV
    df = pd.read_csv("epa-sea-level.csv")

    # 2 Crear el gráfico de dispersión
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # 3 Ajuste lineal usando todos los datos (1880 - 2014)
    res = linregress(df["Year"],df["CSIRO Adjusted Sea Level"])

    # Crear los años para la proyección hasta 2050
    years_extended = pd.Series(range(1880,2051))
    sea_level_pred = res.slope * years_extended + res.intercept
    plt.plot(years_extended, sea_level_pred, 'r', label="Tendencia 1880-2050")

    # 4 Ajuste lineal usando solo datos desde el año 2000
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])

    years_recent = pd.Series(range(2000,2051))
    sea_level_pred_recent = res_recent.slope * years_recent + res_recent.intercept
    plt.plot(years_recent, sea_level_pred_recent, 'g', label="Tendencia 2000-2050")

    # 5 Configurar etiquetas y título
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()

    # 6 Guardar imagen y devolver la figura
    plt.savefig("sea_level_plot.png")
    return plt.gca()
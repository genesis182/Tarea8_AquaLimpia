import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scripts.funciones_analisis import (
    cargar_datos,
    limpiar_datos,
    calcular_indicadores,
    resumen_por_planta,
    analizar_calidad_datos,
    guardar_modelo_resumen
)

ruta_datos = "datos/dataset_set_A_aguas_residuales.xlsx"

df = cargar_datos(ruta_datos)

print("\nPrimeros registros:")
print(df.head())

print("\nInformación del dataset:")
print(df.info())

print("\nValores nulos:")
print(df.isnull().sum())

df = limpiar_datos(df)

df = calcular_indicadores(df)

calidad = analizar_calidad_datos(df)

print("\nCalidad de datos:")
print(calidad)

resumen = resumen_por_planta(df)

print("\nResumen por planta:")
print(resumen)

operaciones = df[[
    "fecha_registro",
    "planta",
    "caudal_entrada_m3_d",
    "DBO_entrada_mg_L",
    "DBO_salida_mg_L",
    "energia_aeracion_kWh",
    "lodos_generados_kg_d",
    "eficiencia_dbo_%",
    "alerta_dbo"
]]

operaciones.to_excel(
    "salidas/reporte_area_operaciones.xlsx",
    index=False
)

gestion_ambiental = df[[
    "fecha_registro",
    "planta",
    "DBO_salida_mg_L",
    "cumplimiento_norma",
    "alerta_dbo"
]]

gestion_ambiental.to_excel(
    "salidas/reporte_gestion_ambiental.xlsx",
    index=False
)

guardar_modelo_resumen(
    resumen,
    "salidas/resumen_por_planta.joblib"
)

plt.figure(figsize=(10,6))

sns.barplot(
    data=df,
    x="planta",
    y="DBO_salida_mg_L"
)

plt.title("DBO salida promedio por planta")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "graficos/dbo_salida_por_planta.png"
)

plt.show()

plt.figure(figsize=(10,6))

sns.barplot(
    data=df,
    x="planta",
    y="eficiencia_dbo_%"
)

plt.title(
    "Eficiencia promedio de remoción DBO"
)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "graficos/eficiencia_dbo_por_planta.png"
)

plt.show()

plt.figure(figsize=(8,5))

sns.countplot(
    data=df,
    x="cumplimiento_norma"
)

plt.title(
    "Cumplimiento normativo"
)

plt.tight_layout()

plt.savefig(
    "graficos/cumplimiento_normativo.png"
)

plt.show()

plt.figure(figsize=(10,6))

sns.scatterplot(
    data=df,
    x="caudal_entrada_m3_d",
    y="DBO_salida_mg_L",
    hue="cumplimiento_norma"
)

plt.title(
    "Caudal de entrada vs DBO salida"
)

plt.tight_layout()

plt.savefig(
    "graficos/caudal_vs_dbo_salida.png"
)

plt.show()

print("\nAnálisis finalizado correctamente.")
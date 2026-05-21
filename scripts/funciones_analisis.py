import pandas as pd
import numpy as np
from scipy import stats
import joblib

def cargar_datos(ruta):
    return pd.read_excel(ruta)

def limpiar_datos(df):

    df = df.copy()

    df["fecha_registro"] = pd.to_datetime(
        df["fecha_registro"],
        errors="coerce"
    )

    df = df.drop_duplicates()

    return df

def calcular_indicadores(df):

    df = df.copy()

    df["eficiencia_dbo_%"] = (
        (
            df["DBO_entrada_mg_L"]
            - df["DBO_salida_mg_L"]
        )
        / df["DBO_entrada_mg_L"]
    ) * 100

    df["alerta_dbo"] = np.where(
        df["cumplimiento_norma"] == "No cumple",
        "Alerta",
        "Normal"
    )

    return df

def resumen_por_planta(df):

    resumen = df.groupby("planta").agg({

        "caudal_entrada_m3_d": "mean",
        "DBO_entrada_mg_L": "mean",
        "DBO_salida_mg_L": "mean",
        "eficiencia_dbo_%": "mean",
        "energia_aeracion_kWh": "mean",
        "lodos_generados_kg_d": "mean"

    }).round(2)

    return resumen

def analizar_calidad_datos(df):

    calidad = pd.DataFrame({

        "columna": df.columns,
        "valores_nulos": df.isnull().sum().values,
        "tipo_dato": df.dtypes.astype(str).values

    })

    return calidad

def guardar_modelo_resumen(objeto, ruta):

    joblib.dump(objeto, ruta)
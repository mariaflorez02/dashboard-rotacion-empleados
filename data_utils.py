import pandas as pd
import streamlit as st
from scipy import stats


@st.cache_data
def cargar_datos(ruta="Dataset.csv"):
    return pd.read_csv(ruta)


def filtrar_datos(df, roles, rango_edad):
    return df[
        (df["JobRole"].isin(roles))
        & (df["Age"].between(rango_edad[0], rango_edad[1]))
    ]


def tasa_rotacion_por_cargo(df):
    # reindex garantiza que existan las dos columnas aunque el filtro deje solo "No" o solo "Yes"
    ct = pd.crosstab(df["JobRole"], df["Attrition"]).reindex(
        columns=["No", "Yes"], fill_value=0
    )
    ct["Total"] = ct["No"] + ct["Yes"]
    ct["Tasa"] = ct["Yes"] / ct["Total"] * 100
    ct = ct.sort_values("Tasa", ascending=False)
    promedio = (df["Attrition"] == "Yes").mean() * 100
    return ct, promedio


@st.cache_data
def prueba_ingreso_rotacion(df):
    se_quedo = df.loc[df["Attrition"] == "No", "MonthlyIncome"]
    se_fue = df.loc[df["Attrition"] == "Yes", "MonthlyIncome"]
    t_stat, p_valor = stats.ttest_ind(se_quedo, se_fue, equal_var=False)
    return {
        "media_quedo": float(se_quedo.mean()),
        "media_fue": float(se_fue.mean()),
        "t": float(t_stat),
        "p": float(p_valor),
    }

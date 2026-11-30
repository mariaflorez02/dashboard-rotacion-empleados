import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("dark_background")

COLOR_FONDO = "#0E1117"
PALETA_ROTACION = {"No": "steelblue", "Yes": "tomato"}


# Utilidades 
def _aplicar_fondo(fig, ax):
    fig.patch.set_facecolor(COLOR_FONDO)
    ax.set_facecolor(COLOR_FONDO)


def _traducir_leyenda_rotacion(ax):
    leg = ax.get_legend()
    leg.set_title("Rotación")
    for texto in leg.get_texts():
        if texto.get_text() == "Yes":
            texto.set_text("Sí")
    return leg


# Gráficos 
def grafico_rotacion_cargo(ct, promedio):
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.barplot(x=ct["Tasa"], y=ct.index, orient="h", color="tomato", ax=ax)
    for i, (tasa, yes, total) in enumerate(zip(ct["Tasa"], ct["Yes"], ct["Total"])):
        ax.text(tasa + 0.5, i, f"{tasa:.1f} %  ({yes}/{total})", va="center", fontsize=14)
    ax.axvline(promedio, color="white", linestyle="--", linewidth=1,
               label=f"Promedio general = {promedio:.1f} %")
    ax.set_xlim(0, ct["Tasa"].max() * 1.25)
    ax.set_xlabel("Porcentaje de empleados que se fueron", fontweight="bold")
    ax.set_ylabel("Cargo", fontweight="bold")
    ax.legend(fontsize=14)
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_experiencia_ingreso(df):
    x, y = "TotalWorkingYears", "MonthlyIncome"
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.scatterplot(
        data=df, x=x, y=y, hue="Attrition",
        hue_order=["No", "Yes"], palette=PALETA_ROTACION,
        alpha=0.6, edgecolor=None, ax=ax,
    )
    sns.regplot(data=df, x=x, y=y, scatter=False, color="white",
                line_kws={"linewidth": 1.5, "linestyle": "--"}, ax=ax)
    ax.set_xlabel("Años de experiencia laboral", fontweight="bold")
    ax.set_ylabel("Ingreso mensual", fontweight="bold")
    _traducir_leyenda_rotacion(ax)
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_multivariable(df):
    """Edad, ingreso mensual, años de experiencia (tamaño) y horas extra (color)."""
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.scatterplot(
        data=df, x="Age", y="MonthlyIncome",
        size="TotalWorkingYears", sizes=(20, 300),
        hue="OverTime", hue_order=["No", "Yes"],
        palette={"No": "seagreen", "Yes": "darkorange"},
        alpha=0.5, edgecolor="white", linewidth=0.3, ax=ax,
    )
    handles, labels = ax.get_legend_handles_labels()
    traduccion = {"OverTime": "Horas extra", "TotalWorkingYears": "Años de experiencia"}
    labels = [traduccion.get(l, l) for l in labels]
    ax.legend(handles, labels, bbox_to_anchor=(1.02, 1), loc="upper left", frameon=False)
    ax.set_xlabel("Edad", fontweight="bold")
    ax.set_ylabel("Ingreso mensual", fontweight="bold")
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_genero(df):
    conteo = df["Gender"].value_counts()
    etiquetas = conteo.index.map({"Male": "Hombres", "Female": "Mujeres"})
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.pie(
        conteo,
        labels=etiquetas,
        colors={"#52AD54", "#DAAE4D"},
        autopct="%1.1f%%",
        startangle=90,
        radius=0.85,
    )
    _aplicar_fondo(fig, ax)
    return fig


def grafico_ingreso_genero_rotacion(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=df, x="Gender", y="MonthlyIncome",
        order=["Female", "Male"],
        hue="Attrition", hue_order=["No", "Yes"],
        palette=PALETA_ROTACION,
        estimator="mean", errorbar=("ci", 95), capsize=0.1, ax=ax,
    )
    for contenedor in ax.containers:
        ax.bar_label(contenedor, fmt="%.0f", label_type="center",
                     color="white", fontweight="bold")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Mujeres", "Hombres"])
    _traducir_leyenda_rotacion(ax)
    ax.set_xlabel("Género", fontweight="bold")
    ax.set_ylabel("Ingreso mensual promedio", fontweight="bold")
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_ingreso_nivel(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=df, x="JobLevel", y="MonthlyIncome",
        palette="Greens",
        estimator="mean", errorbar=("ci", 95), capsize=0.1, ax=ax,
    )
    ax.set_xlabel("Nivel de trabajo", fontweight="bold")
    ax.set_ylabel("Ingreso mensual promedio", fontweight="bold")
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_horas_extra(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(
        data=df, x="OverTime",
        hue="Attrition", hue_order=["No", "Yes"],
        palette=PALETA_ROTACION,
        discrete=True, stat="proportion", common_norm=False,
        multiple="dodge", shrink=0.8, linewidth=0, ax=ax,
    )
    leg = _traducir_leyenda_rotacion(ax)
    leg._set_loc(2)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Si", "No"])
    ax.set_xlabel("Horas extra", fontweight="bold")
    ax.set_ylabel("Proporción de empleados (0.0 = 0% - 1.0 = 100%)", fontweight="bold")
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig


def grafico_satisfaccion(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(
        data=df, x="EnvironmentSatisfaction",
        hue="Attrition", hue_order=["No", "Yes"],
        palette=PALETA_ROTACION,
        discrete=True, stat="proportion", common_norm=False,
        multiple="dodge", shrink=0.8, linewidth=0, ax=ax,
    )
    leg = _traducir_leyenda_rotacion(ax)
    leg._set_loc(2)
    ax.set_xlabel("Ambiente laboral en escala de 1-4", fontweight="bold")
    ax.set_ylabel("Proporción de empleados (0.0 = 0% - 1.0 = 100%)", fontweight="bold")
    ax.set_xticks([1, 2, 3, 4])
    fig.tight_layout()
    _aplicar_fondo(fig, ax)
    return fig

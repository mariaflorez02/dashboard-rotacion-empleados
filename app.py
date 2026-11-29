import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


plt.style.use("dark_background")
st.set_page_config(page_title="EDA Dashboard: Rotación de empleados", layout="wide")

# Título
st.title("¿Por qué se van los empleados? Análisis de rotación (IBM HR Analytics)")

# Carga de datos
@st.cache_data
def cargar_datos():
    return pd.read_csv("Dataset.csv")
df = cargar_datos()

# Sidebar con filtros
with st.sidebar:
    st.header("Filtros")
    # Filtro categórico
    roles = st.multiselect(
        "Puesto de trabajo:",
        options=sorted(df["JobRole"].unique()),
        default=sorted(df["JobRole"].unique()),
    )
    # Filtro numérico
    edad_min, edad_max = int(df["Age"].min()), int(df["Age"].max())
    rango_edad = st.slider("Rango de edad:", edad_min, edad_max, (edad_min, edad_max))

df_filtrado = df[
    (df["JobRole"].isin(roles)) &
    (df["Age"].between(rango_edad[0], rango_edad[1]))
]
# Aviso si los filtros dejan la tabla vacía
if df_filtrado.empty:
    st.warning("No hay empleados con esos filtros. Prueba ampliando la selección.")
    st.stop()

##############################################
# Métricas clave de ingresos mensuales y tabla
st.header("Exploración de datos")
col1, col2, col3 = st.columns(3)
col1.metric("Empleados", len(df_filtrado))
col2.metric("Ingreso mensual promedio", f"${df_filtrado['MonthlyIncome'].mean():,.0f}")
col3.metric("Variación del ingreso respecto al promedio", f"${df_filtrado['MonthlyIncome'].std():,.0f}")
st.dataframe(df_filtrado, use_container_width=True)

##############################################
st.header("Visualizaciones")

# Grafico 1: Tasa de rotación según el cargo
st.subheader("Tasa de rotación según el cargo")
ct = pd.crosstab(df_filtrado["JobRole"], df_filtrado["Attrition"])
ct["Total"] = ct["No"] + ct["Yes"]
ct["Tasa"] = ct["Yes"] / ct["Total"] * 100
ct = ct.sort_values("Tasa", ascending=False)
promedio = (df_filtrado["Attrition"] == "Yes").mean() * 100

fig1, ax1 = plt.subplots(figsize=(12, 4))
sns.barplot(x=ct["Tasa"], y=ct.index, orient="h", color="tomato", ax=ax1)
for i, (tasa, yes, total) in enumerate(zip(ct["Tasa"], ct["Yes"], ct["Total"])):
    ax1.text(tasa + 0.5, i, f"{tasa:.1f} %  ({yes}/{total})", va="center", fontsize=14)
ax1.axvline(promedio, color="white", linestyle="--", linewidth=1, label=f"Promedio general = {promedio:.1f} %")
ax1.set_xlim(0, ct["Tasa"].max() * 1.25)
ax1.set_xlabel("Porcentaje de empleados que se fueron", fontweight='bold')
ax1.set_ylabel("Cargo", fontweight='bold')
ax1.legend(fontsize=14)
plt.tight_layout()
fig1.patch.set_facecolor("#0E1117")
ax1.set_facecolor("#0E1117")
st.pyplot(fig1)


# Grafico 2: Relacion entre experiencia total e ingreso mensual
st.subheader("Años de experiencia vs. ingreso mensual")
x, y = "TotalWorkingYears", "MonthlyIncome"
fig2, ax2= plt.subplots(figsize=(12, 6))
sns.scatterplot(
    data=df_filtrado, x=x, y=y, hue="Attrition",
    hue_order=["No", "Yes"],
    palette={"No": "steelblue", "Yes": "tomato"},
    alpha=0.6, edgecolor=None
)
sns.regplot(data=df_filtrado, x=x, y=y, scatter=False, color="white",
            line_kws={"linewidth": 1.5, "linestyle": "--"})
plt.xlabel("Años de experiencia laboral",fontweight='bold')
plt.ylabel("Ingreso mensual", fontweight='bold')
leg = ax2.get_legend()
leg.set_title("Rotación")
for texto in leg.get_texts():
    if texto.get_text() == "Yes":
        texto.set_text("Sí")
plt.tight_layout()
fig2.patch.set_facecolor("#0E1117")
ax2.set_facecolor("#0E1117")
st.pyplot(fig2)


# Grafico 3: relacion entre multiples variables: edad, ingreso mensual, experiencia y horas extra
st.subheader("Edad, ingreso mensual, experiencia y horas extra")
fig3, ax3 = plt.subplots(figsize=(12, 6))
sns.scatterplot(
    data=df_filtrado, x="Age", y="MonthlyIncome",
    size="TotalWorkingYears", sizes=(20, 300),
    hue="OverTime", hue_order=["No", "Yes"],
    palette={"No": "seagreen", "Yes": "darkorange"},
    alpha=0.5, edgecolor="white", linewidth=0.3,
    ax=ax3
)
handles, labels = ax3.get_legend_handles_labels()
traduccion = {"OverTime": "Horas extra", "TotalWorkingYears": "Años de experiencia"}
labels = [traduccion.get(l, l) for l in labels]
ax3.legend(handles, labels, bbox_to_anchor=(1.02, 1), loc="upper left", frameon=False)
ax3.set_xlabel("Edad", fontweight='bold')
ax3.set_ylabel("Ingreso mensual", fontweight='bold')
plt.tight_layout()
fig3.patch.set_facecolor("#0E1117")
ax3.set_facecolor("#0E1117")
st.pyplot(fig3)


col_c, col_d = st.columns(2)
# Grafico 4: distribución de empleados por genero
with col_c: 
    st.subheader("Distribución de empleados por genero")
    conteo = df_filtrado['Gender'].value_counts()
    etiquetas = conteo.index.map({"Male": "Hombres", "Female": "Mujeres"})
    fig4, ax4 = plt.subplots(figsize=(6, 3))
    ax4.pie(
        conteo,
        labels=etiquetas,
        colors={"#52AD54","#DAAE4D"},
        autopct='%1.1f%%',
        startangle=90,
        radius=0.85,
    )
    #plt.title('Proporción de empleados según su Genero (Gender)')
    fig4.patch.set_facecolor("#0E1117")
    ax4.set_facecolor("#0E1117")
    st.pyplot(fig4)


# Gráfico 5: ingreso segun el genero y la rotación 
with col_d:
    st.subheader("Ingreso mensual promedio según género y rotación")
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=df_filtrado, x="Gender", y="MonthlyIncome",
        order=["Female", "Male"],
        hue="Attrition", hue_order=["No", "Yes"],
        palette={"No": "steelblue", "Yes": "tomato"},
        estimator="mean", errorbar=("ci", 95), capsize=0.1
    )
    for contenedor in ax5.containers:
        ax5.bar_label(contenedor, fmt="%.0f", label_type="center", color="white", fontweight="bold")
    ax5.set_xticks([0, 1])
    ax5.set_xticklabels(["Mujeres", "Hombres"])
    leg = ax5.get_legend()
    leg.set_title("Rotación")
    for texto in leg.get_texts():
        if texto.get_text() == "Yes":
            texto.set_text("Sí")
    ax5.set_xlabel("Género", fontweight='bold')
    ax5.set_ylabel("Ingreso mensual promedio",  fontweight='bold')
    plt.tight_layout()
    fig5.patch.set_facecolor("#0E1117")
    ax5.set_facecolor("#0E1117")
    st.pyplot(fig5)

##############################################
st.header("Validación estadística")
st.markdown("**Pregunta:** ¿las personas que se van de la empresa ganan, en promedio, menos que las que se quedan?")

# Se usa el dataset completo (sin filtros) para que coincida con la Tarea 3
se_quedo = df[df["Attrition"] == "No"]["MonthlyIncome"]
se_fue = df[df["Attrition"] == "Yes"]["MonthlyIncome"]

t_stat, p_valor = stats.ttest_ind(se_quedo, se_fue, equal_var=False)

c1, c2 = st.columns(2)
c1.metric("Ingreso mensual promedio de quienes se quedaron", f"${se_quedo.mean():,.0f}")
c2.metric("Ingreso mensual promedio de quienes se fueron", f"${se_fue.mean():,.0f}")

if p_valor < 0.05:
    st.success(
        "La diferencia es lo bastante grande como para que sea muy poco probable que sea casualidad. "
        "Esto no demuestra que el sueldo sea la causa de la renuncia, pero sí que ambos grupos son distintos."
    )
else:
    st.info("La diferencia es pequeña y podría deberse al azar.")

with st.expander("Ver detalle técnico"):
    st.write(f"Prueba t de Welch: t = {t_stat:.4f}, p = {p_valor:.4e}")

############################################################################
st.header("Hallazgos")

st.subheader("¿Qué analicé?")
st.markdown("""
Una muestra de 1470 empleados de IBM, con información sobre aspectos demograficos, laborales y economicos de los trabajadores como: su edad, 
género, estado civil, estudios, cargo y nivel, años de experiencia, número de empresas en las que ha trabajado, ingreso mensual, si hacen 
horas extra, cuanto tiempo lleva en su último trabajo y su satisfacción con el ambiente laboral, además si se han ido de la empresa o no. 

La pregunta que se busca responder es **¿qué características de los empleados están asociadas con que se vallan o no de la empresa y cuáles 
podrían orientar acciones de retención?**, lo cual le permite al área de recursos humanos diseñar estrategias de retención más informadas 
y reducir costos de reclutamiento, capacitación y pérdida de conocimiento. 
""")

st.subheader("¿Qué encontré?")
st.markdown("""
No hay una característica que se asocie fuertemente con la rotación, pero si hay varias que se asocian de manera moderada y que pueden orientar acciones de retención:

- Los empleados que más se van de la empresa pertenecen a los cargos de representante de ventas (39.8%), técnico de laboratorio (23.9%) y recursos humanos (23.1%), 
que pertenecen a los niveles de trabajo 1, 2 y 3 es decir empleados con menos años de experiencia y que ganan menos dinero (en el nivel 3 los empleados en promedio 
ganan 10,000), mientras que los empleados que menos se van de la empresa son los directores de investigación (2,5%) y gerentes (4.9%) que pertenecen a los niveles 
de trabajo 4 y 5, es decir empleados con más años de experiencia y que ganan más dinero (en el nivel 5 los empleados en promedio ganan 19,000).

- Las horas extra (si o no) se relaciona moderadamente con la rotación, ya que hay una diferencia significativa de las horas extra entre los que se fueron y los que 
se quedaron que descarta que sea una casualidad, pero solo un poco más del 50% de los que hicieron horas extra se fueron de la empresa. Esta es una 
característica que no se asocia con el nivel de experiencia, ingresos o edad, por lo que no se ha podido determinar si se asocia con otras variables.

- Hay más cantidad de hombres que de mujeres en la empresa (60 % frente a 40 %), pero los sueldos y la rotación son similares en ambos géneros y en los dos grupos 
quienes se van tienen sueldos más bajos.

-  La satisfacción de los empleados con el ambiente laboral (escala del 1-4) es mayor en los empleados que se quedaron que en los que se fueron, aunque los 
que se fueron y los que se quedaron están repartidos en los 4 niveles, los que se quedaron tienen una mayor proporción en los niveles 3 y 4 (un poco más del 60% sumando los 2 niveles), mientras que 
los que se fueron tienen una mayor proporción en el nivel 1 (30%). 

- Otras características relacionadas, aunque muy levemente con la decisión de irse o quedarse son: la distancia entre la casa y el trabajo, hay una tendencia muy leve 
de que, a mayor distancia entre la casa y el trabajo, mayor es la posibilidad de rotación. y Mayor nivel de opciones sobre acciones y compromiso con el trabajo generan
menor rotación, quizás porque los empleados están más involucrados, aunque no se profundizo en estas por ser relaciones muy leves y no se pudo determinar si se asocian 
con otras variables.
""")

# Grafico 1: Tasa de rotación según el cargo
st.subheader("Tasa de rotación según el cargo")
ct = pd.crosstab(df_filtrado["JobRole"], df_filtrado["Attrition"])
ct["Total"] = ct["No"] + ct["Yes"]
ct["Tasa"] = ct["Yes"] / ct["Total"] * 100
ct = ct.sort_values("Tasa", ascending=False)
promedio = (df_filtrado["Attrition"] == "Yes").mean() * 100

fig1, ax1 = plt.subplots(figsize=(12, 4))
sns.barplot(x=ct["Tasa"], y=ct.index, orient="h", color="tomato", ax=ax1)
for i, (tasa, yes, total) in enumerate(zip(ct["Tasa"], ct["Yes"], ct["Total"])):
    ax1.text(tasa + 0.5, i, f"{tasa:.1f} %  ({yes}/{total})", va="center", fontsize=14)
ax1.axvline(promedio, color="white", linestyle="--", linewidth=1, label=f"Promedio general = {promedio:.1f} %")
ax1.set_xlim(0, ct["Tasa"].max() * 1.25)
ax1.set_xlabel("Porcentaje de empleados que se fueron", fontweight='bold')
ax1.set_ylabel("Cargo", fontweight='bold')
ax1.legend(fontsize=14)
plt.tight_layout()
fig1.patch.set_facecolor("#0E1117")
ax1.set_facecolor("#0E1117")
st.pyplot(fig1)

col_e, col_f = st.columns(2)
# Gráfico 6: ingreso por nivel de trabajo
with col_e:
    st.subheader("Ingreso mensual promedio según el nivel del trabajo")
    fig7, ax7 = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=df_filtrado, x="JobLevel", y="MonthlyIncome",
        palette="Greens",
        estimator="mean", errorbar=("ci", 95), capsize=0.1
    )
    ax7.set_xlabel("Nivel de trabajo", fontweight='bold')
    ax7.set_ylabel("Ingreso mensual promedio",  fontweight='bold')
    plt.tight_layout()
    fig7.patch.set_facecolor("#0E1117")
    ax7.set_facecolor("#0E1117")
    st.pyplot(fig7)

# grafico 7: Horas extra y rotación
with col_f:
    st.subheader("Horas extra según la rotación")
    fig8, ax8 = plt.subplots(figsize=(6, 4))
    sns.histplot(
    data=df_filtrado,
    x="OverTime",
    hue="Attrition",hue_order=["No", "Yes"],
    palette={"No": "steelblue", "Yes": "tomato"},
    discrete=True,
    stat="proportion",
    common_norm=False,
    multiple="dodge",
    shrink=0.8,
    linewidth=0,
    ax=ax8,
    )
    leg = ax8.get_legend()
    leg.set_title("Rotación")
    for texto in leg.get_texts():
        if texto.get_text() == "Yes":
            texto.set_text("Sí")
    leg._set_loc(2)
    ax8.set_xticks([0, 1])
    ax8.set_xticklabels(["Si", "No"])
    ax8.set_xlabel("Horas extra", fontweight='bold')
    ax8.set_ylabel("Proporción de empleados (0.0 = 0% - 1.0 = 100%)",  fontweight='bold')
    plt.tight_layout()
    fig8.patch.set_facecolor("#0E1117")
    ax8.set_facecolor("#0E1117")
    st.pyplot(fig8)

col_g, col_h = st.columns(2)
# Gráfico 5: ingreso segun el genero y la rotación 
with col_g:
    st.subheader("Ingreso mensual promedio según género y rotación")
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    sns.barplot(
        data=df_filtrado, x="Gender", y="MonthlyIncome",
        order=["Female", "Male"],
        hue="Attrition", hue_order=["No", "Yes"],
        palette={"No": "steelblue", "Yes": "tomato"},
        estimator="mean", errorbar=("ci", 95), capsize=0.1
    )
    for contenedor in ax5.containers:
        ax5.bar_label(contenedor, fmt="%.0f", label_type="center", color="white", fontweight="bold")
    ax5.set_xticks([0, 1])
    ax5.set_xticklabels(["Mujeres", "Hombres"])
    leg = ax5.get_legend()
    leg.set_title("Rotación")
    for texto in leg.get_texts():
        if texto.get_text() == "Yes":
            texto.set_text("Sí")
    ax5.set_xlabel("Género", fontweight='bold')
    ax5.set_ylabel("Ingreso mensual promedio",  fontweight='bold')
    plt.tight_layout()
    fig5.patch.set_facecolor("#0E1117")
    ax5.set_facecolor("#0E1117")
    st.pyplot(fig5)

# Grafico 8: satisfacción de los empleados con el ambiente laboral
with col_h: 
    st.subheader("Satisfacción de los empleados con el ambiente laboral")
    fig6, ax6 = plt.subplots(figsize=(6, 4))
    sns.histplot(
    data=df_filtrado,
    x="EnvironmentSatisfaction",
    hue="Attrition",hue_order=["No", "Yes"],
    palette={"No": "steelblue", "Yes": "tomato"},
    discrete=True,
    stat="proportion",
    common_norm=False,
    multiple="dodge",
    shrink=0.8,
    linewidth=0,
    ax=ax6,
    )
    leg = ax6.get_legend()
    leg.set_title("Rotación")
    for texto in leg.get_texts():
        if texto.get_text() == "Yes":
            texto.set_text("Sí")
    leg._set_loc(2)
    ax6.set_xlabel("Ambiente laboral en escala de 1-4", fontweight='bold')
    ax6.set_ylabel("Proporción de empleados (0.0 = 0% - 1.0 = 100%)",  fontweight='bold')
    ax6.set_xticks([1, 2, 3, 4])
    plt.tight_layout()
    fig6.patch.set_facecolor("#0E1117")
    ax6.set_facecolor("#0E1117")
    st.pyplot(fig6)


st.subheader("¿Qué significa?")
st.markdown("""
- No se encontró una característica que fuese la causa de la rotación, solo se encontraron algunas características que coinciden con la rotación en una moderada cantidad
de casos, lo que sugiere que la decisión de dejar la empresa no se debe a un o unos motivos específicos, existen distintas razones. Se debe aclarar que esto no significa
que la empresa no pueda implementar acciones que le ayuden a retener a sus empleados. 

- La edad, los años trabajados, el nivel del cargo y el ingreso están relacionados entre sí y también con la rotación, lo cual tiene sentido lógico: con la edad se acumula 
experiencia, y con ella se accede a mejores cargos y sueldos. Esto sugiere un patrón de estabilidad: los empleados con cargos altos, más ingresos y más años 
trabajados tienden a permanecer en la empresa, mientras que los más jóvenes, con menos experiencia, menos antigüedad y menores ingresos tienden a irse más, aunque esta no 
es una causa solo es una relación ya que hay empleados con cargos altos e ingresos elevados que deciden irse. 

- Las horas extra son el factor independiente que más se relaciona con la rotación, si los empleados hacen horas extra hay más posibilidades de que se vallan de la 
empresa.  

- el género de los empleados no se asocia con la rotación, aunque hay más hombres que mujeres en la empresa, los sueldos y la rotación son similares en ambos géneros. 
""")

st.subheader("¿Qué se recomendaría?")
st.markdown("""
- Ofrecer más oportunidades de crecimiento profesional a los empleados más jóvenes, para motivarlos a que se queden en la empresa, 
especialmente los que tienen cargos de representantes de ventas, técnicos de laboratorio y recursos humanos, que son los que mas 
tendencia tienen a abandonar la empresa.

- Revisar la carga de horas extra, recopilando información precisa sobre la cantidad que realiza cada empleado para verificar 
si una mayor cantidad de horas extra motiva la rotación y reducirlas si es necesario.

- Fomentar la mejora del ambiente laboral, aunque no parece un factor determinante en la salida de los empleados, quienes 
permanecen en la empresa tienden a calificarlo mejor, por lo que podría ser una línea de acción para motivar la retención.

- Explorar más afondo las causas de la rotación de empleados con cargos altos y sueldos elevados, ya que no se ha podido determinar que los factores 
analizados en este estudio sean los que motivan su salida de la empresa.

- Explorar más a fondo las variables de opciones sobre acciones y compromiso con el trabajo y su relación con otras variables,  
en este análisis no se profundizó en estas por ser relaciones muy leves, pero pueden dar indicios para diseñar estrategias de retención.
""")
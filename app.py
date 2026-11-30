import matplotlib.pyplot as plt
import streamlit as st

import charts
from data_utils import (
    cargar_datos,
    filtrar_datos,
    prueba_ingreso_rotacion,
    tasa_rotacion_por_cargo,
)

st.set_page_config(page_title="EDA Dashboard: Rotación de empleados", layout="wide")

def mostrar(fig, cerrar=True):
    """Muestra una figura de Matplotlib y la cierra para liberar memoria."""
    st.pyplot(fig)
    if cerrar:
        plt.close(fig)

# Título y sidebar
st.title("¿Por qué se van los empleados? Análisis de rotación (IBM HR Analytics)")

df = cargar_datos()
ROLES_DISPONIBLES = sorted(df["JobRole"].unique())
EDAD_MIN, EDAD_MAX = int(df["Age"].min()), int(df["Age"].max())

if "roles" not in st.session_state:
    st.session_state["roles"] = ROLES_DISPONIBLES
if "rango_edad" not in st.session_state:
    st.session_state["rango_edad"] = (EDAD_MIN, EDAD_MAX)


def seleccionar_todos():
    st.session_state["roles"] = ROLES_DISPONIBLES


def limpiar_seleccion():
    st.session_state["roles"] = []


def restablecer_filtros():
    st.session_state["roles"] = ROLES_DISPONIBLES
    st.session_state["rango_edad"] = (EDAD_MIN, EDAD_MAX)


with st.sidebar:
    st.header("Filtros")
    st.button("Seleccionar todos los puestos", on_click=seleccionar_todos)
    st.button("Limpiar selección", on_click=limpiar_seleccion)
    roles = st.multiselect("Puesto de trabajo:", options=ROLES_DISPONIBLES, key="roles")
    rango_edad = st.slider("Rango de edad:", EDAD_MIN, EDAD_MAX, key="rango_edad")
    st.button("Restablecer filtros", on_click=restablecer_filtros)

df_filtrado = filtrar_datos(df, roles, rango_edad)

# Aviso si los filtros dejan la tabla vacía
if df_filtrado.empty:
    st.warning("No hay empleados con esos filtros. Prueba ampliando la selección.")
    st.stop()

# Figuras que se reutilizan en 2 pestañas
ct, promedio = tasa_rotacion_por_cargo(df_filtrado)
fig_rotacion_cargo = charts.grafico_rotacion_cargo(ct, promedio)
fig_ingreso_genero = charts.grafico_ingreso_genero_rotacion(df_filtrado)

# La tabla se actualiza sin recargar toda la página
@st.fragment
def seccion_tabla(df_tabla):
    if st.checkbox("Mostrar tabla de datos", value=True):
        st.dataframe(df_tabla, width="stretch")

# Pestañas
tab_datos, tab_visual, tab_validacion, tab_hallazgos = st.tabs([
        "Resumen y datos",
        "Exploración visual",
        "Validación estadística",
        "Hallazgos y recomendaciones",
])

# ------------------------- Resumen y datos ---------------------------------
with tab_datos:
    st.header("Exploración de datos")
    col1, col2, col3 = st.columns(3)
    col1.metric("Empleados", len(df_filtrado))
    col2.metric("Ingreso mensual promedio", f"${df_filtrado['MonthlyIncome'].mean():,.0f}")
    col3.metric(
        "Variación del ingreso respecto al promedio",
        f"${df_filtrado['MonthlyIncome'].std():,.0f}",
    )
    seccion_tabla(df_filtrado)

# ------------------------- Exploración visual ------------------------------
with tab_visual:
    st.header("Visualizaciones")

    st.subheader("Tasa de rotación según el cargo")
    mostrar(fig_rotacion_cargo, cerrar=False)

    st.subheader("Años de experiencia vs. ingreso mensual")
    mostrar(charts.grafico_experiencia_ingreso(df_filtrado))

    st.subheader("¿Cómo se relacionan la edad, el ingreso, la experiencia y las horas extra?")
    st.caption(
        "Cada punto es un empleado: el eje horizontal es la edad, el vertical el ingreso mensual, "
        "el tamaño del punto son los años de experiencia y el color indica si hace horas extra."
    )
    mostrar(charts.grafico_multivariable(df_filtrado))

    col_c, col_d = st.columns(2)
    with col_c:
        st.subheader("Distribución de empleados por genero")
        mostrar(charts.grafico_genero(df_filtrado))
    with col_d:
        st.subheader("Ingreso mensual promedio según género y rotación")
        mostrar(fig_ingreso_genero, cerrar=False)

# ------------------------- Validación estadística --------------------------
with tab_validacion:
    st.header("Validación estadística")
    st.markdown(
        "**Pregunta:** ¿las personas que se van de la empresa ganan, en promedio, "
        "menos que las que se quedan?"
    )
    st.caption("Se usa el dataset completo para el analisis, no se ven afectado por los filtros de cargo y edad.")

    # Se usa el dataset completo para que coincida con la Tarea 3 
    prueba = prueba_ingreso_rotacion(df)

    c1, c2 = st.columns(2)
    c1.metric("Ingreso mensual promedio de quienes se quedaron", f"${prueba['media_quedo']:,.0f}")
    c2.metric("Ingreso mensual promedio de quienes se fueron", f"${prueba['media_fue']:,.0f}")

    if prueba["p"] < 0.05:
        st.success(
            " El ingreso mensual se asocia con la rotación, pero no se puede afirmar que sea su causa. Los empleados que se fueron ganan, " 
            "en promedio, menos que los que se quedaron, y la prueba estadística indica que es muy poco probable que esa diferencia se deba al " 
            "azar. Sin embargo, esto no demuestra que el sueldo sea el motivo de la renuncia: el ingreso está relacionado con otras variables, " 
            "como el nivel del cargo, la edad y los años de experiencia, que también podrían influir. Por eso, revisar los salarios de los cargos " 
            "de nivel bajo puede ser una línea de acción para explorar junto con otras, no una solución segura para reducir la rotación."
            
        )
    else:
        st.info("La diferencia es pequeña y podría deberse al azar.")

    with st.expander("Ver detalle técnico"):
        st.write(f"Prueba t de Welch: t = {prueba['t']:.4f}, p = {prueba['p']:.4e}")

# ------------------------- Hallazgos y recomendaciones ---------------------
with tab_hallazgos:
    st.header("Hallazgos")

    st.subheader("¿Qué analicé?")
    st.markdown("""
Una muestra de 1,470 empleados de IBM, con información demográfica, laboral y económica: edad,
género, estado civil, estudios, cargo y nivel, años de experiencia, número de empresas en las que ha trabajado,
ingreso mensual, si hacen horas extra, cuánto tiempo lleva en su último trabajo y su satisfacción con el ambiente
laboral, además de si se han ido de la empresa o no.

La pregunta que se busca responder es **¿qué características de los empleados están asociadas con que se vayan o no
de la empresa y cuáles podrían orientar acciones de retención?** Esto le permite al área de recursos humanos diseñar
estrategias de retención más informadas y reducir costos de reclutamiento, capacitación y pérdida de conocimiento.
""")

    st.subheader("¿Qué encontré?")
    st.markdown("""
No hay una característica que se asocie fuertemente con la rotación, pero sí hay varias que se asocian de manera
moderada y pueden orientar acciones de retención.

- **Los cargos de nivel bajo son los que más se van.** Representantes de ventas (39.8%), técnicos de laboratorio (23.9%)
  y recursos humanos (23.1%). Pertenecen a los niveles 1, 2 y 3: menos años de experiencia y menores ingresos
  (en el nivel 3 ganan en promedio 10,000).
- **Los cargos de nivel alto son los que menos se van.** Directores de investigación (2.5%) y gerentes (4.9%), de los
  niveles 4 y 5: más experiencia y mayores ingresos (en el nivel 5 ganan en promedio 19,000).
- **Las horas extra se relacionan moderadamente con la rotación.** La diferencia entre quienes se fueron y quienes se
  quedaron descarta que sea casualidad, pero solo un poco más del 50% de los que hicieron horas extra se fueron.
  No se asocia con experiencia, ingresos o edad, y no se pudo determinar si se asocia con otras variables.
- **El género no marca diferencia.** Hay más hombres que mujeres (60 % frente a 40 %), pero los sueldos y la rotación
  son similares en ambos géneros; en los dos grupos, quienes se van tienen sueldos más bajos.
- **Quienes se quedaron valoran mejor el ambiente laboral (escala 1-4).** Un poco más del 60% de ellos está en los
  niveles 3 y 4, mientras que quienes se fueron se concentran más en el nivel 1 (30%). Ambos grupos están repartidos en los 4 niveles.
- **Otras relaciones muy leves.** A mayor distancia entre la casa y el trabajo, hay una leve tendencia a mayor rotación;
  y más opciones sobre acciones y mayor compromiso con el trabajo se asocian con menor rotación, quizás porque los
  empleados están más involucrados. No se profundizó en ellas por ser relaciones muy leves.
""")

    # Gráficos de apoyo 
    st.subheader("Tasa de rotación según el cargo")
    mostrar(fig_rotacion_cargo)

    col_e, col_f = st.columns(2)
    with col_e:
        st.subheader("Ingreso mensual promedio según el nivel del trabajo")
        mostrar(charts.grafico_ingreso_nivel(df_filtrado))
    with col_f:
        st.subheader("Horas extra según la rotación")
        mostrar(charts.grafico_horas_extra(df_filtrado))

    col_g, col_h = st.columns(2)
    with col_g:
        st.subheader("Ingreso mensual promedio según género y rotación")
        mostrar(fig_ingreso_genero)
    with col_h:
        st.subheader("Satisfacción de los empleados con el ambiente laboral")
        mostrar(charts.grafico_satisfaccion(df_filtrado))

    st.subheader("¿Qué significa?")
    st.markdown("""
- **No hay una causa única de la rotación.** Solo se encontraron características que coinciden con la rotación en una
  cantidad moderada de casos, así que la decisión de irse responde a distintas razones. Esto no significa que la
  empresa no pueda actuar para retener a sus empleados.
- **Edad, experiencia, nivel e ingreso van de la mano.** Con la edad se acumula experiencia, y con ella se accede a
  mejores cargos y sueldos. Los empleados con cargos altos, más ingresos y más años trabajados tienden a permanecer,
  y los más jóvenes tienden a irse más. Es una relación, no una causa: también hay empleados con cargos altos e
  ingresos elevados que deciden irse.
- **Las horas extra son el factor independiente que más se relaciona con la rotación.** Si los empleados hacen horas
  extra, hay más posibilidades de que se vayan.
- **El género no se asocia con la rotación.** Aunque hay más hombres que mujeres, los sueldos y la rotación son
  similares en ambos géneros.
""")

    st.subheader("¿Qué se recomendaría?")
    st.markdown("""
- **Dar más oportunidades de crecimiento a los empleados más jóvenes.** Sobre todo en los cargos de representante de
  ventas, técnico de laboratorio y recursos humanos, que son los que más tienden a abandonar la empresa.
- **Revisar la carga de horas extra.** Recopilar información precisa de cuántas hace cada empleado para verificar si
  más horas extra motivan la rotación y reducirlas si es necesario.
- **Fomentar un mejor ambiente laboral.** No parece determinante en la salida, pero quienes permanecen lo califican
  mejor, por lo que podría ser una línea de acción para la retención.
- **Explorar a fondo la salida de empleados con cargos altos y sueldos elevados.** Los factores analizados no
  explican por qué se van.
""")

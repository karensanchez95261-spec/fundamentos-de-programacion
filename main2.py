
import streamlit as st
import pandas as pd
import plotly.express as px
import random

# ==========================================
# 1. CONFIGURACIÓN
# ==========================================

st.set_page_config(
    page_title="Dashboard de estudiantes",
    page_icon="🎓",
    layout="wide"
)

VINO = "#7C0E44"
BEIGE = "#DED6C1"
VERDE = "#89A482"
BLANCO = "#FFFFFF"
FONDO = "#F5F3EF"
TEXTO = "#292329"
GRIS = "#625B60"

# ==========================================
# 2. ESTILOS Y CONTRASTE
# ==========================================

st.markdown(f"""
<style>

/* Fondo general */
.stApp {{
    background-color: {FONDO};
    color: {TEXTO};
}}

/* Texto general */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp small,
.stApp div {{
    color: {TEXTO};
}}

/* Títulos */
h1, h2, h3, h4 {{
    color: {VINO} !important;
    font-weight: 700 !important;
}}

/* Encabezado */
.dashboard-subtitle {{
    color: {GRIS} !important;
    font-size: 15px;
    margin-bottom: 25px;
}}

/* Barra lateral */
[data-testid="stSidebar"] {{
    background-color: {BEIGE};
}}

[data-testid="stSidebar"] * {{
    color: {TEXTO} !important;
}}

/* Selectores */
[data-baseweb="select"] > div {{
    background-color: {BLANCO} !important;
    border-color: {VINO} !important;
}}

[data-baseweb="select"] input {{
    color: {TEXTO} !important;
}}

/* Tarjetas */
.kpi-card {{
    background-color: {BLANCO};
    padding: 23px;
    border-radius: 14px;
    border-left: 6px solid {VINO};
    box-shadow: 0 3px 12px rgba(0,0,0,0.07);
}}

.kpi-title {{
    color: {GRIS} !important;
    font-size: 13px;
    font-weight: 700;
}}

.kpi-value {{
    color: {VINO} !important;
    font-size: 30px;
    font-weight: 800;
}}

/* Tarjetas informativas */
.info-card {{
    background-color: {BEIGE};
    padding: 17px 20px;
    border-radius: 12px;
    border-left: 5px solid {VERDE};
    color: {TEXTO} !important;
    font-size: 14px;
    font-weight: 500;
    margin: 15px 0 20px 0;
}}

.info-card p {{
    color: {TEXTO} !important;
}}

/* Pestañas */
button[data-baseweb="tab"] {{
    background-color: {BEIGE} !important;
    border-radius: 9px 9px 0 0;
    border: none !important;
}}

button[data-baseweb="tab"] p {{
    color: {VINO} !important;
    font-weight: 700 !important;
}}

button[data-baseweb="tab"][aria-selected="true"] {{
    background-color: {VINO} !important;
}}

button[data-baseweb="tab"][aria-selected="true"] p {{
    color: {BLANCO} !important;
}}

/* Botones */
.stButton button {{
    background-color: {VINO};
    color: {BLANCO} !important;
    border: none;
    border-radius: 9px;
}}

.stButton button p {{
    color: {BLANCO} !important;
    font-weight: 600;
}}

.stButton button:hover {{
    background-color: #5D0A33;
    border: none;
}}

/* Métricas */
[data-testid="stMetric"] {{
    background-color: {BLANCO};
    padding: 15px;
    border-radius: 12px;
    border-left: 5px solid {VERDE};
}}

[data-testid="stMetricLabel"] p {{
    color: {GRIS} !important;
}}

[data-testid="stMetricValue"] {{
    color: {VINO} !important;
}}

/* Tabla desplegable */
[data-testid="stExpander"] {{
    background-color: {BLANCO};
    border: 1px solid {BEIGE};
    border-radius: 10px;
}}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {{
    color: {VINO} !important;
    font-weight: 700;
}}

/* Separadores */
hr {{
    border-color: {BEIGE};
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. CARGAR DATOS
# ==========================================

ruta = "database\Estudiantes_Matriculados_en_Programas_Académicos_-_Institución_Universitaria_Colegio_Mayor_de_Antioquia_20261126.csv"
@st.cache_data
def cargar_datos(ruta):
    return pd.read_csv(ruta)

df = cargar_datos(ruta)

# ==========================================
# 4. COLUMNAS
# ==========================================

columnas = {
    "Tipo de inscripción": "TIPO INSCRIPCION",
    "Programa": "PROGRAMA",
    "Sexo biológico": "SEXO BIOLOGICO"
}

for columna in columnas.values():
    if columna not in df.columns:
        st.error(f"No se encontró la columna: {columna}")
        st.stop()

for columna in columnas.values():
    df[columna] = df[columna].astype("string").str.strip()

# ==========================================
# 5. ENCABEZADO
# ==========================================

st.title("🎓 Dashboard de Estudiantes Matriculados")

st.markdown("""
<p class="dashboard-subtitle">
Institución Universitaria Colegio Mayor de Antioquia
</p>
""", unsafe_allow_html=True)

# ==========================================
# 6. FILTROS
# ==========================================

st.sidebar.title("Panel de filtros")
st.sidebar.caption("Selecciona las categorías de análisis")

selecciones = {}

for nombre, columna in columnas.items():

    temporal = df.copy()

    for otra_columna in columnas.values():
        if otra_columna != columna:
            valor = st.session_state.get(
                f"filtro_{otra_columna}", "Todos"
            )

            if valor != "Todos":
                temporal = temporal[
                    temporal[otra_columna] == valor
                ]

    opciones = sorted(
        temporal[columna].dropna().unique().tolist()
    )

    opciones = ["Todos"] + opciones

    valor_actual = st.session_state.get(
        f"filtro_{columna}", "Todos"
    )

    if valor_actual not in opciones:
        valor_actual = "Todos"

    selecciones[columna] = st.sidebar.selectbox(
        nombre,
        opciones,
        index=opciones.index(valor_actual),
        key=f"filtro_{columna}"
    )

df_filtrado = df.copy()

for columna, valor in selecciones.items():
    if valor != "Todos":
        df_filtrado = df_filtrado[
            df_filtrado[columna] == valor
        ]

st.sidebar.divider()

if st.sidebar.button("Restablecer filtros", use_container_width=True):
    for columna in columnas.values():
        st.session_state[f"filtro_{columna}"] = "Todos"
    st.rerun()

# ==========================================
# 7. INDICADORES
# ==========================================

total = len(df_filtrado)
programas = df_filtrado["PROGRAMA"].nunique()
inscripciones = df_filtrado["TIPO INSCRIPCION"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">TOTAL DE ESTUDIANTES</div>
        <div class="kpi-value">{total:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">PROGRAMAS ACADÉMICOS</div>
        <div class="kpi-value">{programas:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">TIPOS DE INSCRIPCIÓN</div>
        <div class="kpi-value">{inscripciones:,}</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()

# ==========================================
# 8. FRASES ALEATORIAS
# ==========================================

frases = {
    "TIPO INSCRIPCION": [
        "Cada inscripción representa una nueva oportunidad de formación.",
        "Las modalidades de ingreso reflejan diferentes trayectorias académicas.",
        "Conocer el ingreso estudiantil permite comprender la dinámica institucional."
    ],

    "PROGRAMA": [
        "La diversidad de programas fortalece nuestra oferta académica.",
        "Cada programa contribuye al desarrollo profesional de sus estudiantes.",
        "La educación superior impulsa nuevas oportunidades para la sociedad."
    ],

    "SEXO BIOLOGICO": [
        "Los datos permiten analizar la composición de la población estudiantil.",
        "La estadística facilita la comprensión de nuestra comunidad académica.",
        "Los registros permiten conocer la distribución de los estudiantes."
    ]
}

# ==========================================
# 9. FUNCIÓN DE GRÁFICOS
# ==========================================

def crear_grafico(data, columna, titulo):

    conteo = (
        data[columna]
        .dropna()
        .value_counts()
        .reset_index()
    )

    conteo.columns = ["Categoría", "Cantidad"]
    conteo = conteo.sort_values("Cantidad", ascending=True)

    fig = px.bar(
        conteo,
        x="Cantidad",
        y="Categoría",
        orientation="h",
        text="Cantidad",
        color="Cantidad",
        color_continuous_scale=[
            BEIGE,
            VERDE,
            VINO
        ]
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(
            size=13,
            color=TEXTO
        ),
        marker_line_width=0,
        cliponaxis=False
    )

    fig.update_layout(
        title=dict(
            text=titulo,
            font=dict(size=20, color=VINO)
        ),
        template="plotly_white",
        height=450,
        font=dict(
            family="Arial",
            color=TEXTO,
            size=13
        ),
        xaxis_title="Cantidad de estudiantes",
        yaxis_title="",
        coloraxis_showscale=False,
        plot_bgcolor=BLANCO,
        paper_bgcolor=BLANCO,
        margin=dict(l=30, r=55, t=75, b=45),
        hoverlabel=dict(
            bgcolor=VINO,
            font_color=BLANCO
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E8E4DE",
        zeroline=False,
        tickfont=dict(color=TEXTO)
    )

    fig.update_yaxes(
        showgrid=False,
        tickfont=dict(color=TEXTO)
    )

    return fig

# ==========================================
# 10. PESTAÑAS
# ==========================================

tab1, tab2, tab3 = st.tabs([
    "📋 Tipo de inscripción",
    "🎓 Programa",
    "👥 Sexo biológico"
])

def mostrar_categoria(data, columna, titulo):

    st.subheader(titulo)

    frase = random.choice(frases[columna])

    st.markdown(
        f'<div class="info-card">{frase}</div>',
        unsafe_allow_html=True
    )

    if data[columna].dropna().empty:
        st.info("No hay datos disponibles para esta selección.")
        return

    fig = crear_grafico(
        data,
        columna,
        titulo
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )

with tab1:
    mostrar_categoria(
        df_filtrado,
        "TIPO INSCRIPCION",
        "Distribución por tipo de inscripción"
    )

with tab2:
    mostrar_categoria(
        df_filtrado,
        "PROGRAMA",
        "Distribución por programa académico"
    )

with tab3:
    mostrar_categoria(
        df_filtrado,
        "SEXO BIOLOGICO",
        "Distribución por sexo biológico"
    )

# ==========================================
# 11. TABLA OCULTA
# ==========================================

with st.expander("📊 Consultar tabla de datos"):

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# 12. PIE DE PÁGINA
# ==========================================

st.divider()

st.caption(
    "Dashboard estadístico | "
    "Institución Universitaria Colegio Mayor de Antioquia"
)

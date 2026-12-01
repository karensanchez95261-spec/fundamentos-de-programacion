
import pandas as pd
import streamlit as st
import unicodedata

st.set_page_config(page_title="Limpieza de Datos", layout="wide")

st.title("Limpieza de Datos")

# Ruta del archivo original
ruta = "database\\Presuntos_Suicidios._Colombia,_2015_a_2024._Cifras_definitivas_20261126.csv"

try:
    # Leer dataset
    df = pd.read_csv(ruta, encoding="utf-8-sig", low_memory=False)

    st.subheader("1. Dataset original")

    filas, columnas = df.shape

    c1, c2 = st.columns(2)
    c1.metric("Filas originales", filas)
    c2.metric("Columnas originales", columnas)

    # Normalizar nombres de columnas:
    # minúsculas, sin espacios adicionales y sin tildes
    def normalizar_nombre(nombre):
        nombre = nombre.strip().lower()
        nombre = unicodedata.normalize("NFKD", nombre)
        nombre = "".join(
            caracter for caracter in nombre
            if not unicodedata.combining(caracter)
        )
        nombre = nombre.replace(" ", "_")
        return nombre

    df.columns = [normalizar_nombre(col) for col in df.columns]

    # Eliminar columnas que no se utilizarán
    columnas_eliminar = [
        "pais_de_nacimiento",
        "pertenencia_etnica",
        "localidad_del_hecho",
        "pueblo_indigena",
        "orientacion_sexual",
        "identidad_de_genero",
        "transgenero"
    ]

    df.drop(
        columns=columnas_eliminar,
        inplace=True,
        errors="ignore"
    )

    # Cambiar nombres de columnas
    equivalencias = {
        "ano_del_hecho": "anio",
        "sexo_de_la_victima": "sexo",
        "departamento_del_hecho_dane": "departamento",
        "zona_del_hecho": "zona",
        "rango_de_hora_del_hecho_x_3_horas": "rango_hora",
        "circunstancia_del_hecho_detallada": "circunstancia",
        "mecanismo_causal_de_la_lesion_fatal": "mecanismo_causal",
        "diagnostico_topografico_de_la_lesion_fatal": "diagnostico_topografico",
        "razon_del_suicidio": "razon"
    }

    df.rename(columns=equivalencias, inplace=True)

    # Seleccionar columnas necesarias
    columnas_seleccionadas = [
        "anio",
        "ciclo_vital",
        "sexo",
        "estado_civil",
        "escolaridad",
        "mes_del_hecho",
        "departamento",
        "zona",
        "rango_hora",
        "circunstancia",
        "mecanismo_causal",
        "diagnostico_topografico",
        "razon"
    ]

    # Identificar columnas faltantes
    columnas_faltantes = [
        col for col in columnas_seleccionadas
        if col not in df.columns
    ]

    if columnas_faltantes:
        st.warning(
            "No se encontraron estas columnas: "
            + ", ".join(columnas_faltantes)
        )

    # Crear columnas faltantes si es necesario
    for col in columnas_faltantes:
        df[col] = pd.NA

    # Seleccionar y organizar las 13 columnas
    df = df[columnas_seleccionadas].copy()

    # Eliminar filas completamente nulas
    df.dropna(axis=0, how="all", inplace=True)

    # Limpiar datos de texto
    for columna in df.columns:
        df[columna] = (
            df[columna]
            .astype("string")
            .str.strip()
        )

    # Mostrar dimensiones después de la limpieza
    st.subheader("2. Dimensiones del dataset después de la limpieza")

    filas, columnas = df.shape

    c1, c2 = st.columns(2)
    c1.metric("Filas", filas)
    c2.metric("Columnas", columnas)

    # Vista previa del dataset
    st.subheader("3. Vista previa del dataset")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    # Opción para mostrar todos los datos
    mostrar_todo = st.checkbox("Mostrar todos los datos")

    if mostrar_todo:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    # Guardar dataset limpio
    df.to_csv(
        "database/datos_limpios.csv",
        index=False,
        encoding="utf-8-sig"
    )

    st.success("Dataset limpio y guardado correctamente.")

except FileNotFoundError:
    st.error("No se encontró el archivo CSV. Verifica la ruta.")

except Exception as e:
    st.error(f"Ocurrió un error durante la limpieza: {e}")

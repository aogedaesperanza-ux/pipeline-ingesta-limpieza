import pandas as pd


def extraer_datos(url_csv: str) -> pd.DataFrame:
    """
    Lee un dataset CSV desde una fuente pública y optimiza los tipos de datos
    (downcasting numérico y conversión a category) para reducir consumo de RAM.
    """
    print("1. Extrayendo datos...")
    df = pd.read_csv(url_csv)

    # Downcasting numérico para optimizar memoria en enteros y flotantes
    for col in df.select_dtypes(include=["int64"]).columns:
        df[col] = pd.to_numeric(df[col], downcast="integer")
    for col in df.select_dtypes(include=["float64"]).columns:
        df[col] = pd.to_numeric(df[col], downcast="float")

    # Conversión de texto de baja cardinalidad a 'category'
    for col in df.select_dtypes(include=["object"]).columns:
        if df[col].nunique() / len(df) < 0.5:
            df[col] = df[col].astype("category")

    return df


def transformar_datos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el dataset: normaliza nombres de columnas, elimina duplicados
    y gestiona valores nulos de forma justificada.
    """
    print("2. Transformando y limpiando datos...")
    df_limpio = df.copy()

    # Normalización de encabezados a snake_case
    df_limpio.columns = (
        df_limpio.columns.str.strip().str.lower().str.replace(" ", "_")
    )

    # Eliminación de filas duplicadas exactas
    filas_antes = len(df_limpio)
    df_limpio = df_limpio.drop_duplicates()
    print(f"   -> Duplicados eliminados: {filas_antes - len(df_limpio)}")

    # Imputación de nulos:
    # - Numéricos: mediana (robusta frente a outliers)
    for col in df_limpio.select_dtypes(include=["number"]).columns:
        if df_limpio[col].isnull().sum() > 0:
            df_limpio[col] = df_limpio[col].fillna(df_limpio[col].median())

    # - Categóricos/Texto: moda (valor más frecuente)
    for col in df_limpio.select_dtypes(include=["category", "object"]).columns:
        if df_limpio[col].isnull().sum() > 0:
            df_limpio[col] = df_limpio[col].fillna(df_limpio[col].mode()[0])

    return df_limpio


def cargar_datos(df: pd.DataFrame, ruta_salida: str) -> None:
    """
    Exporta el dataset limpio a formato columnar Parquet.
    """
    print(f"3. Cargando datos procesados en '{ruta_salida}'...")
    df.to_parquet(ruta_salida, engine="pyarrow", index=False)
    print("   -> ¡Carga completada con éxito!")

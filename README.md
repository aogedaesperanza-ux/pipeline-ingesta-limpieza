# Pipeline de Ingesta y Limpieza de Datos (ETL)

## Descripción del Proyecto
Pipeline modular desarrollado en Python utilizando **Pandas** y **PyArrow** para automatizar el proceso de Extracción, Transformación y Carga (ETL) de datos tabulares, preparando los datos de manera eficiente y reproducible para flujos de Machine Learning.

## Estructura del Repositorio
```text
├── src/
│   ├── __init__.py          # Inicialización del paquete Python
│   └── etl_pipeline.py      # Módulo con las funciones independientes de ETL
├── main.py                  # Script principal de orquestación y ejecución
├── requirements.txt         # Dependencias del proyecto
├── .gitignore               # Exclusión de datasets crudos (*.csv), artefactos (*.parquet) y caché
└── README.md                # Documentación técnica del flujo

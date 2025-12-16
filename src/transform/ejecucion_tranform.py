from extract.utils import setup_logging
import pandas as pd
import os

class DataTransformer():
    """ Clase para transformar datos extraídos """
    def __init__(self):
        self.logger = setup_logging()
        self.raw_path = "data/raw"
        self.stage_path = "data/stage"

    def eliminar_columnas(self, df, columnas):
        """ Elimina columnas específicas """
        self.logger.info(f"Eliminando columnas: {columnas}")
        return df.drop(columns=columnas, errors="ignore")

    def eliminar_vacias(self, df):
        """ Elimina columnas vacías de un DataFrame """
        self.logger.info("Iniciando eliminar_vacias")
        df_cleaned = df.dropna(axis=1, how='all')
        self.logger.info("Finalizando eliminar_vacias")
        return df_cleaned

    def transformar_fechas(self, df, columnas):
        """ Esta funcion separa la fecha de la hora en columnas distintas """
        self.logger.info("Iniciando transformar_fechas")
        for col in columnas:
            if col in df.columns:
                df[f"{col}_date"] = pd.to_datetime(df[col]).dt.date
                df[f"{col}_time"] = pd.to_datetime(df[col]).dt.time
                df.drop(columns=[col], inplace=True)
        self.logger.info("Finalizando transformar_fechas")
        return df
    def desanidar_columnas(self, df, columnas):
        """ Desanida columnas que contienen diccionarios """
        self.logger.info("Iniciando desanidar_columnas")
        for col in columnas:
            if col in df.columns:
                desanidado = pd.json_normalize(df[col])
                desanidado.columns = [f"{col}_{subcol}" for subcol in desanidado.columns]
                df = pd.concat([df.drop(columns=[col]), desanidado], axis=1)
        self.logger.info("Finalizando desanidar_columnas")
        return df
    
    def guardar_parquet(self, df, nombre_archivo):
        """ Guarda el DataFrame en formato Parquet """
        ruta = f"etl_buk/data/stage/{nombre_archivo}.parquet"
        self.logger.info(f"Iniciando guardar_parquet en {ruta}")
        df.to_parquet(ruta, index=False)
        self.logger.info("Finalizando guardar_parquet")


    # 🔐 CONFIGURACIÓN CENTRAL
    def _get_transform_config(self) -> dict:
        return {
            "employees": {
                "drop_cols": ["metadata", "links"],
                "fecha_cols": ["created_at", "updated_at"],
                "desanidar_cols": ["company", "department", "position"]
            },
            "attendance": {
                "drop_cols": [],
                "fecha_cols": ["date"],
                "desanidar_cols": []
            },
            "payroll": {
                "drop_cols": ["metadata", "links"],
                "fecha_cols": ["pay_date", "created_at", "updated_at"],
                "desanidar_cols": ["employee", "concepts"]
            },
        }

    # 🔧 TRANSFORMADOR PRINCIPAL
    def _apply_transforms(self, df: pd.DataFrame, endpoint: str) -> pd.DataFrame:
        config = self._get_transform_config().get(endpoint, {
            "drop_cols": [],
            "fecha_cols": [],
            "desanidar_cols": []
        })

        self.logger.info(f"Aplicando transformaciones para {endpoint}")

        df = self.eliminar_vacias(df)
        df = df.drop(columns=config["drop_cols"], errors="ignore")
        df = self.transformar_fechas(df, config["fecha_cols"])
        df = self.desanidar_columnas(df, config["desanidar_cols"])

        return df

    # 🚀 EJECUCIÓN COMPLETA
    def run_all(self):
        self.logger.info("Iniciando transformación completa")

        for file in os.listdir(self.raw_path):
            if not file.endswith(".csv"):
                continue

            endpoint = file.replace(".csv", "")
            ruta = os.path.join(self.raw_path, file)

            self.logger.info(f"Procesando {file}")

            df = pd.read_csv(ruta)
            df = self._apply_transforms(df, endpoint)

            salida = os.path.join(self.stage_path, f"{endpoint}.parquet")
            df.to_parquet(salida, index=False)

            self.logger.info(f"✓ {endpoint} transformado")

        self.logger.info("Finalizando transformación completa")

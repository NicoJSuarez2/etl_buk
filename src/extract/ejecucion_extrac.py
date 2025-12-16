import pandas as pd 
import dotenv
import requests
from utils import setup_logging

class BukDataExtractor:
    """ Clase para extraer datos desde la API de Buk """

    def __init__(self):
        self.logger = setup_logging()


    def credenciales(self):
        """ Funcion para obtener las credenciales desde el archivo .env """
        self.logger.info("Iniciando credenciales")
        base_url = "https://api.buk.cl/api/v1"
        self.logger.info("Finalizando credenciales")
        return base_url

    def endpoints(self):
        """ Funcion que devuelve un diccionario con los endpoints disponibles """
        self.logger.info("Iniciando endpoints")
        endpoints = {
            "employees": "/employees",
            "attendance": "/attendance",
            "payroll": "/payroll",
            "time_off": "/time_off",
            "departments": "/departments",
            "positions": "/positions",
            "contracts": "/contracts",
            "organizational_structure": "/organizational_structure",
            "benefits": "/benefits",
            "performance": "/performance_evaluations"
        }
        self.logger.info("Finalizando endpoints")
        return endpoints

    def fetch_data(self, url: str) -> dict:
        """ Función básica para hacer peticiones a un endpoint """
        self.logger.info(f"Iniciando fetch_data para URL: {url}")
        API_KEY = dotenv.get_key(".env", "BUK_API_KEY")
        headers = {
            "Authorization": f"Bearer {API_KEY}"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        self.logger.info("Finalizando fetch_data")
        return response.json()

    def fetch_with_pagination(self, base_url: str, endpoint: str) -> pd.DataFrame:
        """ Función para manejar paginación y devolver DataFrame completo """
        self.logger.info(f"Iniciando fetch_with_pagination para endpoint: {endpoint}")
        all_data = []
        page = 1
        
        while True:
            url = f"{base_url}{endpoint}?page={page}"
            data = self.fetch_data(url)
            
            if not data.get('data'):
                break
                
            all_data.extend(data['data'])
            
            if page >= data.get('total_pages', 1):
                break
                
            page += 1
        
        self.logger.info("Finalizando fetch_with_pagination")
        return pd.DataFrame(all_data)
    
    def save_to_csv(self, df: pd.DataFrame, filename: str):
        """ Funcion para guardar un dataframe en un archivo CSV """
        self.logger.info(f"Iniciando save_to_csv para {filename}")
        ruta = "data/raw/"
        df.to_csv(ruta + filename, index=False)
        self.logger.info("Finalizando save_to_csv")

    def leer_todos_endpoints(self):
        """ Lee todos los endpoints con paginación y guarda en CSV """
        self.logger.info("Iniciando leer_todos_endpoints")
        base_url = self.credenciales()
        
        for name, endpoint in self.endpoints().items():
            self.logger.info(f"Extrayendo {name}...")
            df = self.fetch_with_pagination(base_url, endpoint)
            filename = f"{name}.csv"
            self.save_to_csv(df, filename)
            self.logger.info(f"✓ {name} guardado ({len(df)} registros)")
        
        self.logger.info("Finalizando leer_todos_endpoints")

    def ejecucion_extrac(self):
        """ Funcion principal para ejecutar la extraccion de datos """
        self.logger.info("Iniciando ejecucion_extrac")
        self.leer_todos_endpoints()
        self.logger.info("Finalizando ejecucion_extrac")

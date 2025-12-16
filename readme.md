# ========================================
# =            EN DESARROLLO             =
# ========================================

# ETL Buk

Pipeline ETL para extraer datos paginados de la API de Buk, guardarlos en CSV y transformarlos a Parquet.

## Flujo rápido
- `main.py`: orquesta el proceso → extracción y transformación.
- Extracción (`src/extract/ejecucion_extrac.py`): llama a todos los endpoints paginados y guarda CSV en `data/raw/`.
- Transformación (`src/transform/ejecucion_tranform.py`): limpia y aplana los CSV y escribe Parquet en `data/stage/`.

## Estructura
- `src/extract/ejecucion_extrac.py`: clase `BukDataExtractor` con paginación (`fetch_with_pagination`) y guardado CSV.
- `src/extract/utils.py`: configuración de logging y carpeta `logs/`.
- `src/transform/ejecucion_tranform.py`: clase `DataTransformer` con reglas por endpoint y salida Parquet.
- `data/raw/`: CSV crudos descargados de la API.
- `data/stage/`: Parquet transformados.
- `.env`: debe contener `BUK_API_KEY`.

## Configuración
1) Crear entorno virtual e instalar dependencias (ejemplo):
```
python -m venv .venv
.venv\Scripts\activate
pip install pandas python-dotenv requests pyarrow
```
2) Crear `.env` en la raíz con:
```
BUK_API_KEY=<tu_token>
```

## Uso
Ejecutar el pipeline completo:
```
python main.py
```
Qué ocurre:
- Se usan los endpoints clave de Buk (`employees`, `attendance`, `payroll`, etc.).
- Cada endpoint se recorre página por página con `fetch_with_pagination` y se guarda `data/raw/<endpoint>.csv`.
- Luego `DataTransformer` aplica limpieza, aplanado y genera `data/stage/<endpoint>.parquet`.

## Notas de paginación
- Todos los endpoints se consultan con `?page=n` hasta agotar `total_pages`.
- `fetch_data` maneja la llamada puntual; `fetch_with_pagination` controla el bucle y acumula.

## Logging
- Archivos de log en `etl_buk/logs/app.log` (se crean automáticamente).

## Próximos pasos sugeridos
- Agregar validación de esquema por endpoint.
- Manejar rate limits/reintentos.
- Tests unitarios para extracción y transformación.

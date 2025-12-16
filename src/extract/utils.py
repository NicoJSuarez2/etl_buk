import logging
import os

def setup_logging(
    log_file: str = "etl_buk/logs/app.log",
    level: int = logging.INFO
) -> logging.Logger:
    """Configura y devuelve un logger"""

    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logger = logging.getLogger("etl_buk")
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.FileHandler(log_file)
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

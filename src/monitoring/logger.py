import logging
from datetime import datetime
from src.config.settings import settings
import os
from pathlib import Path

PROJECT_ROOT_FOLDER = Path(__file__).resolve().parents[2]

LOG_DIR = PROJECT_ROOT_FOLDER/'logs'
LOG_DIR.mkdir(parents=True,exist_ok=True)





#Stores the events in the form of logs of our application
def get_logger(
    name: str = 'main_app'
) -> logging.Logger:

    logger = logging.getLogger(name) #Base logger class


    logger.setLevel(logging.INFO)


    if logger.handlers:
        return logger

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%p")
    log_file = os.path.join(LOG_DIR, f"app_{timestamp}.log")

    #File handler
    file_handler = logging.FileHandler(filename=log_file)
    file_handler.setLevel(logging.INFO)


    #Error handler
    error_file = os.path.join(LOG_DIR, f"error_{timestamp}.log")

    error_handler = logging.FileHandler(error_file)
    error_handler.setLevel(logging.ERROR)


    #Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)


    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    error_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)


    return logger
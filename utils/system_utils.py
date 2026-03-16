import os
import sys
import logging
from datetime import datetime

logging.basicConfig(
    filename="system.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_system_info():
    logging.info("Program started")

    logging.info(f"Current Directory: {os.getcwd()}")
    logging.info(f"Python Version: {sys.version}")
    logging.info(f"Current Time: {datetime.now()}")

    return "System information logged successfully."
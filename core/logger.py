import logging
import os

def setup_logger():
    os.makedirs('logs', exist_ok=True)
    logger = logging.getLogger('UtilityApp')
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter('%(asctime)s - [%(levelname)s] - %(message)s')

    # Log to file
    file_handler = logging.FileHandler('logs/tool.log', encoding='utf-8')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Log to console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

logger = setup_logger()

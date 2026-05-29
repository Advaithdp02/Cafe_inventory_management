import logging
import os

from logging.handlers import RotatingFileHandler


def setup_logging():

    os.makedirs("logs", exist_ok=True)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    app_handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=1024 * 1024,
        backupCount=5
    )

    app_handler.setLevel(logging.INFO)
    app_handler.setFormatter(formatter)

    error_handler = RotatingFileHandler(
        "logs/error.log",
        maxBytes=1024 * 1024,
        backupCount=5
    )

    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    logger = logging.getLogger("cafe_app")
    logger.setLevel(logging.INFO)

    logger.addHandler(app_handler)
    logger.addHandler(error_handler)

    return logger
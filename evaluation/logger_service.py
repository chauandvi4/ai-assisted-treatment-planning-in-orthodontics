import os
import sys

from loguru import logger

log_dir_path = "./logs"


def _init_logger_dir() -> None:
    if not os.path.isdir(log_dir_path):
        os.mkdir(log_dir_path)


def init_logger() -> None:
    _init_logger_dir()
    logger.remove()
    logger.add(
        sink=sys.stdout,  # You need to import sys or specify a file
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | <level>{message}</level>"
    )

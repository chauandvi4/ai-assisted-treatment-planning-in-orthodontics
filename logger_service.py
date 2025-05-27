import os

from loguru import logger

log_dir_path = "./logs"


def _init_logger_dir() -> None:
    if not os.path.isdir(log_dir_path):
        os.mkdir(log_dir_path)


def init_logger():
    _init_logger_dir()
    logger.remove()
    logger.add(log_dir_path + "/requests.log",
               format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level}</level> | <level>{message}</level>",
               rotation="1 MB")
    return logger

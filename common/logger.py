# -*- coding: utf-8 -*-
"""统一日志：同时输出到控制台和文件。"""
import logging
import os

from config.settings import LOG_DIR, ensure_dirs

_LOGGER_NAME = "autotest"


def get_logger() -> logging.Logger:
    logger = logging.getLogger(_LOGGER_NAME)
    if logger.handlers:
        return logger

    ensure_dirs()
    logger.setLevel(logging.INFO)

    fmt = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S"
    )

    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    file_handler = logging.FileHandler(
        os.path.join(LOG_DIR, "run.log"), encoding="utf-8"
    )
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger


log = get_logger()


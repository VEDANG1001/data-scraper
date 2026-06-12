"""
logger.py — Colored, file+console logger used across all modules.
"""

import logging
# pyrefly: ignore [missing-import]
import colorlog
from pathlib import Path
from config import Config


def get_logger(name: str = "scraping-apify") -> logging.Logger:
    log_path = Path(Config.LOG_FILE)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    if logger.handlers:
        return logger  # already configured

    logger.setLevel(logging.DEBUG)

    # ── Console handler (colored) ──────────────────────────────────────
    console = colorlog.StreamHandler()
    console.setLevel(logging.INFO)
    console.setFormatter(
        colorlog.ColoredFormatter(
            "%(log_color)s%(asctime)s [%(levelname)s]%(reset)s %(message)s",
            datefmt="%H:%M:%S",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "bold_red",
            },
        )
    )

    # ── File handler (plain) ───────────────────────────────────────────
    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    )

    logger.addHandler(console)
    logger.addHandler(file_handler)
    return logger

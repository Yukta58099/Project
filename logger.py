
import logging
import os
from logging.handlers import RotatingFileHandler


# -------------------- LOG DIRECTORY --------------------

# Create logs directory if it does not exist
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)


# -------------------- LOGGER CONFIGURATION --------------------

# Create application logger
logger = logging.getLogger("PurchaseHub")

# Set minimum logging level
logger.setLevel(logging.INFO)

# Prevent duplicate logs from root logger
logger.propagate = False


# Avoid adding duplicate handlers
if not logger.handlers:

    # Define log message format
    log_format = logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # -------------------- CONSOLE HANDLER --------------------

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)

    # -------------------- FILE HANDLER --------------------

    file_handler = RotatingFileHandler(
        filename=os.path.join(LOG_DIR, "purchasehub.log"),
        maxBytes=5 * 1024 * 1024,  # 5 MB per file
        backupCount=5,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(log_format)

    # Attach handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

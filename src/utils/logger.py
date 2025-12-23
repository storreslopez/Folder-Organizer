import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler
from rich.logging import RichHandler


def setup_logger(
    name: str = "organizer", log_file: Path = None, level: str = "INFO"
) -> logging.Logger:
    """Configures and returns a logger instance."""
    logger = logging.getLogger(name)
    logger.setLevel(level.upper())

    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger

    # Formatting
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Console Handler (Rich)
    # RichHandler automatically handles timestamp and level formatting nicely
    console_handler = RichHandler(rich_tracebacks=True, show_time=True, show_path=False)
    console_handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(console_handler)

    # File Handler
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        # Ensure utf-8 encoding for file to avoid issues there too
        file_handler = RotatingFileHandler(
            log_file, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    return logger

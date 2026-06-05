from loguru import logger
import sys
from pathlib import Path

# Create logs folder
Path("logs").mkdir(exist_ok=True)

logger.remove()

# Console logs
logger.add(
    sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
)

# File logs
logger.add(
    "logs/app.log",
    rotation="10 MB",
    retention="10 days",
    level="INFO"
)

logger.info("Logger initialized")
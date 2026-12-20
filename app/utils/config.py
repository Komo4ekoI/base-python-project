import os
from dataclasses import dataclass
from functools import cache

from dotenv import load_dotenv

from app.utils.custom_logger import CustomLogger


@dataclass(frozen=True, slots=True)
class AppConfig:
    log_level: str


@dataclass(frozen=True, slots=True)
class Config:
    app: AppConfig


@cache
def get_config() -> Config:
    logger = CustomLogger("ConfigLoader")
    logger.info("Loading config")

    load_dotenv()

    return Config(
        app=AppConfig(
            log_level=os.getenv("LOG_LEVER", "INFO").upper(),
        ),
    )

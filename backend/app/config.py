"""Application configuration module."""
from __future__ import annotations

import os
from dataclasses import dataclass
from urllib.parse import quote_plus


@dataclass
class BaseConfig:
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me")
    SQLALCHEMY_DATABASE_URI: str = os.getenv("DATABASE_URL") or _build_database_url() or "sqlite:///domain_manager.db"
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    JSON_SORT_KEYS: bool = False


@dataclass
class DevelopmentConfig(BaseConfig):
    DEBUG: bool = True


@dataclass
class ProductionConfig(BaseConfig):
    DEBUG: bool = False


CONFIG_MAP = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": BaseConfig,
}


def get_config(name: str | None) -> type[BaseConfig]:
    """Return the configuration class for the given environment name."""
    env_name = name or os.getenv("FLASK_ENV", "development")
    return CONFIG_MAP.get(env_name, CONFIG_MAP["default"])


def _build_database_url() -> str | None:
    """Build a Postgres database URL from discrete environment variables."""
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST") or os.getenv("DB_HOST")
    port = os.getenv("POSTGRES_PORT")
    name = os.getenv("POSTGRES_DB")

    if not (user and host and name):
        return None

    password_part = f":{quote_plus(password)}" if password else ""
    port_part = f":{port}" if port else ""
    return f"postgresql://{user}{password_part}@{host}{port_part}/{name}"

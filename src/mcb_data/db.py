from functools import lru_cache

from sqlalchemy import Engine, create_engine

from mcb_data.config import Config, charger_config


@lru_cache(maxsize=4)
def moteur(config: Config | None = None) -> Engine:
    if config is None:
        config = charger_config()
    return create_engine(config.url_postgres(), pool_pre_ping=True)

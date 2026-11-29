"""Les secrets se configurent dans .env et restent hors du code."""

import os
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    wc_url: str
    wc_consumer_key: str = field(repr=False)
    wc_consumer_secret: str = field(repr=False)
    pg_host: str
    pg_port: int
    pg_db: str
    pg_user: str
    pg_password: str = field(repr=False)

    wc_verify: bool = True

    def url_postgres(self) -> str:
        password = quote_plus(self.pg_password)
        return (
            f"postgresql+psycopg://{self.pg_user}:{password}@"
            f"{self.pg_host}:{self.pg_port}/{self.pg_db}"
        )


def charger_config(fichier_env: str | None = ".env") -> Config:
    if fichier_env is not None and Path(fichier_env).is_file():
        load_dotenv(fichier_env, override=False)
    return Config(
        wc_url=os.environ.get("WC_URL", ""),
        wc_consumer_key=os.environ.get("WC_CONSUMER_KEY", ""),
        wc_consumer_secret=os.environ.get("WC_CONSUMER_SECRET", ""),
        wc_verify=os.environ.get("WC_VERIFY_TLS", "true").lower() != "false",
        pg_host=os.environ.get("POSTGRES_HOST", "localhost"),
        pg_port=int(os.environ.get("POSTGRES_PORT", "5433")),
        pg_db=os.environ.get("POSTGRES_DB", "mcb"),
        pg_user=os.environ.get("POSTGRES_USER", "mcb"),
        pg_password=os.environ.get("POSTGRES_PASSWORD", "mcb"),
    )

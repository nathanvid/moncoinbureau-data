import pytest
from sqlalchemy import text

from mcb_data import __main__ as module_main
from mcb_data.config import Config, charger_config
from mcb_data.db import moteur

ENV_TEST = {
    "WC_URL": "https://example.invalid",
    "WC_CONSUMER_KEY": "cle-fictive",
    "WC_CONSUMER_SECRET": "valeur-fictive",
    "POSTGRES_HOST": "postgres",
    "POSTGRES_PORT": "5432",
    "POSTGRES_DB": "cours",
    "POSTGRES_USER": "etudiant",
    "POSTGRES_PASSWORD": "p@ss",
}


def test_config_depuis_env(monkeypatch):
    for variable, valeur in ENV_TEST.items():
        monkeypatch.setenv(variable, valeur)
    config = charger_config(None)
    assert config == Config(
        "https://example.invalid",
        "cle-fictive",
        "valeur-fictive",
        "postgres",
        5432,
        "cours",
        "etudiant",
        "p@ss",
    )
    assert config.url_postgres() == "postgresql+psycopg://etudiant:p%40ss@postgres:5432/cours"


def test_config_par_defaut(monkeypatch):
    for variable in ENV_TEST:
        monkeypatch.delenv(variable, raising=False)
    assert charger_config(None) == Config("", "", "", "localhost", 5433, "mcb", "mcb", "mcb")


def test_etape_absente(monkeypatch, capsys):
    monkeypatch.setattr(module_main, "ETAPES", ["fantome"])
    with pytest.raises(SystemExit) as exc:
        module_main.main(["fantome"])
    assert exc.value.code == 2
    assert capsys.readouterr().err == (
        "Étape « fantome » pas encore écrite : "
        "crée src/mcb_data/fantome.py avec une fonction main().\n"
    )


def test_etape_a_completer(monkeypatch, capsys):
    monkeypatch.setattr(module_main, "ETAPES", ["collecte"])
    with pytest.raises(SystemExit) as exc:
        module_main.main(["collecte"])
    assert exc.value.code == 2
    assert "complète les fonctions de src/mcb_data/collecte.py" in capsys.readouterr().err


@pytest.mark.db
def test_connexion_postgres():
    with moteur().connect() as connexion:
        assert connexion.scalar(text("SELECT 1")) == 1
        schemas = connexion.scalars(text("SELECT schema_name FROM information_schema.schemata"))
        assert {"raw", "core", "staging", "marts"}.issubset(schemas)

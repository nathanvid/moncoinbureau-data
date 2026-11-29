"""Outils partagés par les étapes pour lire et écrire dans Postgres."""

from pathlib import Path

from sqlalchemy import Connection, text

RESSOURCES = ("produits", "variations", "clients", "commandes", "remboursements", "avis")


def ddl(conn: Connection, nom: str) -> None:
    """Exécute le script SQL `schemas/<nom>.sql` (par exemple `raw` ou `core`).

    Écris tes scripts avec `CREATE TABLE IF NOT EXISTS` pour pouvoir les rejouer.
    """
    conn.execute(text((Path(__file__).parent / "schemas" / f"{nom}.sql").read_text()))

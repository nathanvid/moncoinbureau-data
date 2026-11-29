"""Étape 5 : réconciliation. Prouve que `core` correspond à la source."""

from sqlalchemy import Connection

from .api import API


def controler(conn: Connection, api: API) -> list[dict]:
    """Compare des volumes et des montants de `core` à ceux de la boutique.

    Renvoie un contrôle par ligne : nom, attendu (source), obtenu (`core`).
    """
    raise NotImplementedError("à écrire")


def main() -> None:
    """Enregistre les contrôles, affiche les écarts et sort en erreur s'il y en a un."""
    raise NotImplementedError("à écrire")

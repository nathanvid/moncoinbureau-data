"""Étape 1 : collecte. Lit l'API de la boutique et conserve ses réponses dans `raw`."""

from uuid import UUID

from sqlalchemy import Connection

from .api import API


def selectionner(objet: dict) -> dict:
    """Renvoie une copie d'`objet` réduite aux données que tu as décidé de conserver.

    L'objet reçu n'est pas modifié. Justifie dans ton journal chaque donnée écartée.
    """
    raise NotImplementedError("à écrire")


def extraire(api: API, filigranes: dict[str, str]) -> dict[str, list[dict]]:
    """Lit chaque ressource de `stockage.RESSOURCES` et renvoie ses objets.

    `filigranes` donne, par ressource, la date de modification (GMT) à partir de
    laquelle relire : vide pour une collecte complète, rempli pour une collecte
    incrémentale.
    """
    raise NotImplementedError("à écrire")


def enregistrer(conn: Connection, ressource: str, objets: list[dict], execution: UUID) -> dict:
    """Écrit les objets sélectionnés dans `raw.<ressource>` et renvoie des comptes.

    Relancer la collecte sans changement côté boutique ne doit rien ajouter. Une
    nouvelle version d'un objet déjà vu doit être conservée à côté de l'ancienne.
    """
    raise NotImplementedError("à écrire")


def main() -> None:
    """Crée `raw` si besoin, collecte (complète ou incrémentale) et affiche les comptes."""
    raise NotImplementedError("à écrire")

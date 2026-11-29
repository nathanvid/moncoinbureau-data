"""Étape 2 : validation. Contrôle les données de `raw` avec Pandera.

Chaque problème devient une anomalie. Ce qui ne doit pas entrer dans `core` part
en quarantaine avec son motif de rejet.
"""

from decimal import Decimal

from sqlalchemy import Connection


def prix_unitaire(ligne: dict) -> Decimal:
    """Prix unitaire TTC payé pour une ligne de commande, arrondi au centime."""
    raise NotImplementedError("à écrire")


def valider(ressource: str, objets: list[dict]) -> list[dict]:
    """Applique tes règles aux objets d'une ressource, en validation paresseuse (lazy).

    Renvoie une anomalie par problème : règle, ressource, identifiant, champ, valeur.
    """
    raise NotImplementedError("à écrire")


def executer(conn: Connection) -> None:
    """Valide la dernière version de chaque objet de `raw`.

    Enregistre les anomalies et la quarantaine (objet et motif de rejet).
    """
    raise NotImplementedError("à écrire")


def main() -> None:
    """Lance `executer` dans une transaction et affiche le nombre d'anomalies par règle."""
    raise NotImplementedError("à écrire")

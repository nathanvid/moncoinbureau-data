"""Étape 4 : chargement de `core`, le modèle de référence que tu as conçu au J1."""

from sqlalchemy import Connection


def upsert(conn: Connection, table: str, lignes: list[dict]) -> None:
    """Insère ou met à jour des lignes de `core.<table>` sur sa clé primaire.

    Utilise `insert(...).on_conflict_do_update(...)` de SQLAlchemy 2. Charger deux
    fois les mêmes données ne doit rien changer.
    """
    raise NotImplementedError("à écrire")


def preparer(donnees: dict[str, list[dict]]) -> dict[str, list[dict]]:
    """Transforme les objets validés et nettoyés en lignes des tables de `core`."""
    raise NotImplementedError("à écrire")


def main() -> None:
    """Crée `core` si besoin, valide, nettoie, prépare puis charge chaque table."""
    raise NotImplementedError("à écrire")

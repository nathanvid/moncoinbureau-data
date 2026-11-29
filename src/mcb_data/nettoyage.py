"""Étape 3 : nettoyage. Rectifie les formats et garde la trace de chaque modification."""

from sqlalchemy import Connection


def normaliser_email(v: str) -> str:
    """Forme canonique d'une adresse email, pour comparer deux adresses."""
    raise NotImplementedError("à écrire")


def retirer_html(v: str) -> str:
    """Texte brut d'un contenu HTML, entités décodées, sans espaces en bordure."""
    raise NotImplementedError("à écrire")


def nettoyer(ressource: str, objet: dict) -> tuple[dict, list[dict]]:
    """Renvoie l'objet nettoyé et ses corrections (champ, avant, après, règle)."""
    raise NotImplementedError("à écrire")


def executer(conn: Connection) -> None:
    """Nettoie la dernière version de chaque objet de `raw` et enregistre les corrections."""
    raise NotImplementedError("à écrire")


def main() -> None:
    """Lance `executer` dans une transaction et affiche le nombre de corrections par règle."""
    raise NotImplementedError("à écrire")

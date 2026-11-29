"""Accès à l'API REST WooCommerce (v3), en lecture seule."""

from collections.abc import Iterator
from contextlib import contextmanager

import httpx

from .config import charger_config


class CleRefusee(RuntimeError):
    """La boutique refuse la clé d'API (absente, fausse ou changée)."""


class API:
    """Client de la boutique, construit par `boutique()`."""

    def __init__(self, client: httpx.Client):
        self.client = client

    def get(self, chemin: str, **params) -> httpx.Response:
        """Envoie un GET sur `chemin` (relatif à /wp-json/wc/v3/) et renvoie la réponse.

        Lève `CleRefusee`, avec un message qui contient « clé refusée », si la boutique
        répond 401 ou 403. Réessaie lorsque l'erreur est passagère (tenacity) et lève
        une exception pour toute autre erreur HTTP.
        """
        raise NotImplementedError("à écrire")

    def lister(self, chemin: str, **params) -> list[dict]:
        """Renvoie tous les objets d'une ressource paginée, toutes pages confondues.

        Les en-têtes `X-WP-Total` et `X-WP-TotalPages` décrivent la pagination.
        Vérifie que tu as reçu autant d'objets que la boutique en annonce.
        """
        raise NotImplementedError("à écrire")


@contextmanager
def boutique() -> Iterator[API]:
    """Ouvre un client configuré depuis `.env` : `with boutique() as api: ...`."""
    c = charger_config()
    with httpx.Client(
        base_url=c.wc_url.rstrip("/") + "/wp-json/wc/v3/",
        auth=(c.wc_consumer_key, c.wc_consumer_secret),
        verify=c.wc_verify,
        timeout=60,
        follow_redirects=False,
        trust_env=False,
    ) as client:
        yield API(client)

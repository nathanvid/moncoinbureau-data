"""Contrats minimaux des étapes. Ajoute tes propres tests à côté."""

from decimal import Decimal

import httpx
import pytest

from mcb_data.api import API, CleRefusee
from mcb_data.nettoyage import normaliser_email, retirer_html
from mcb_data.validation import prix_unitaire


def test_cle_refusee():
    transport = httpx.MockTransport(lambda _: httpx.Response(401))
    with httpx.Client(base_url="https://exemple.invalid", transport=transport) as client:
        with pytest.raises(CleRefusee, match="clé refusée"):
            API(client).get("orders")


def test_email():
    assert normaliser_email("lea.martin@example.org") == "lea.martin@example.org"
    assert normaliser_email("Lea.Martin@Example.org") == normaliser_email("lea.martin@example.org")


def test_retirer_html():
    assert retirer_html("<p>Un &amp; deux.</p>") == "Un & deux."


def test_prix_unitaire():
    ligne = {"subtotal": "8.50", "subtotal_tax": "1.70", "quantity": 2}
    assert prix_unitaire(ligne) == Decimal("5.10")

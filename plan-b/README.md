# Utiliser la boutique de secours

Si la boutique en ligne est indisponible, le formateur te fournit `boutique.sql.gz`. Place ce fichier dans `plan-b/dump/`, puis lance Docker Desktop. Le premier démarrage importe la base, télécharge WooCommerce et installe les traductions françaises.

Depuis la racine du dépôt, lance ces commandes.

```sh
cd plan-b
bash initialiser.sh
docker compose run --rm -T cli wp eval-file /planb/creer_cle.php --user=formateur
```

La dernière commande affiche ta clé locale en lecture seule. Reporte les valeurs dans le fichier `.env` à la racine du dépôt.

| Variable | Valeur |
| --- | --- |
| `WC_URL` | `https://localhost:8443` |
| `WC_CONSUMER_KEY` | Colonne `consumer_key` |
| `WC_CONSUMER_SECRET` | Colonne `consumer_secret` |

L’API répond à l’adresse `https://localhost:8443/wp-json/wc/v3/`. Pour cette adresse locale uniquement, mets `WC_VERIFY_TLS=false` dans `.env` car le certificat est auto-signé. Garde ta clé dans ton fichier `.env`.

Pour arrêter la boutique depuis `plan-b/`, lance `docker compose down`. Pour reprendre avec la même base et la même clé, lance `docker compose up -d`.

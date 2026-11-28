#!/usr/bin/env bash
set -euo pipefail
WC_VERSION=10.6.2
cd "$(dirname "$0")"
if [[ ! -s dump/boutique.sql.gz ]]; then
  echo 'Place le fichier boutique.sql.gz fourni par le formateur dans plan-b/dump/.' >&2
  exit 1
fi
gzip -t dump/boutique.sql.gz
docker compose up -d
for ((i=1; i<=60; i++)); do
  code=$(curl -sk -o /dev/null -w '%{http_code}' https://localhost:8443/ || true)
  case "$code" in 200|302) break;; esac
  if ((i == 60)); then echo "Boutique indisponible (HTTP $code)." >&2; exit 1; fi
  sleep 2
done
wp=(docker compose run --rm -T cli wp --path=/var/www/html)
"${wp[@]}" core is-installed
version=$("${wp[@]}" plugin get woocommerce --field=version 2>/dev/null || true)
if [[ $version != "$WC_VERSION" ]]; then
  "${wp[@]}" plugin install woocommerce --version="$WC_VERSION" --force
fi
"${wp[@]}" plugin activate woocommerce
"${wp[@]}" language core install fr_FR --activate
"${wp[@]}" language plugin install woocommerce fr_FR
echo 'Depuis plan-b/, crée ta clé locale avec la commande suivante.'
echo 'docker compose run --rm -T cli wp eval-file /planb/creer_cle.php --user=formateur'

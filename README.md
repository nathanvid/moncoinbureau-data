# MonCoinBureau sort de son monolithe

MonCoinBureau vend des souris et des accessoires ergonomiques sur un site WordPress avec WooCommerce. L’entreprise migre vers un front Next.js, confie les commandes à Medusa et place Postgres au centre de sa nouvelle architecture. Tu prends en charge la migration des données.

## Ta mission

Extrais les données de WooCommerce par son API et construis une base Postgres de référence. Modélise les marts avec dbt pour afficher dans Metabase le chiffre d’affaires net mensuel, le panier moyen et le taux de réachat. Dans ton rapport, **prouve que la migration est juste** en comparant tes résultats à la source.

## Ce que tu reçois

Le premier jour, le formateur te donne l’URL de la boutique et une clé d’API personnelle en lecture seule. Les données sont fictives. Tu n’as pas d’accès administrateur. Ta clé peut changer pendant le cours.

## Prérequis

Installe Git, Docker Desktop et [uv](https://docs.astral.sh/uv/).

## Démarrer

Depuis la racine du dépôt, crée ta configuration locale.

```sh
cp .env.example .env
```

Dans `.env`, remplis les variables `WC_*` avec les informations du formateur. Lance Docker Desktop, puis installe les dépendances, démarre les services et vérifie le socle.

```sh
make install
make up
make test
make test-db
```

Ouvre [Metabase](http://localhost:3000). Pour connecter la base du cours, choisis PostgreSQL et saisis ces paramètres.

| Paramètre | Valeur |
| --- | --- |
| Hôte | `postgres` |
| Port | `5432` |
| Base | `mcb` |
| Utilisateur | `lecteur` |
| Mot de passe | `lecteur` |

## Organisation du dépôt

```text
.github/              Configuration GitHub
  workflows/          Contrôles automatiques du dépôt
docker/               Services locaux
  postgres/           Configuration du serveur Postgres
    init/             Initialisation de Postgres
src/                  Sources Python
  mcb_data/           Configuration, accès à l'API et un module par étape
    schemas/          Tes scripts SQL de création de raw et core
tests/                Tests Python
notebooks/            Exploration interactive
dbt/                  Projet dbt et profil de connexion
  macros/             Fonctions partagées par les modèles
  models/             Modèles SQL
    staging/          Vues de préparation
    marts/            Tables pour les indicateurs
plan-b/               Consignes de repli
```

Le dossier `src/mcb_data/` contient un module par étape, dans cet ordre : `collecte`, `validation`, `nettoyage`, `chargement`, `reconciliation`. Chaque fonction y est déclarée et documentée, mais son corps reste à écrire : elle lève `NotImplementedError`. Tu peux renommer, ajouter ou retirer des fonctions si tu justifies ce choix dans ton journal. Le module `api.py` fournit `boutique()`, qui ouvre un client configuré depuis `.env`. Écris toi-même `API.get` et `API.lister`.

Lance une étape avec `make run ETAPE=collecte`, ou toutes avec `make run`. Dans `tests/test_contrats.py`, un test dont la fonction n'est pas encore écrite apparaît comme ignoré (« fonction à écrire »). Il doit passer une fois la fonction écrite. Ajoute tes propres tests à côté.

## Les couches

| Schéma | Rôle |
| --- | --- |
| `raw` | Conserver les réponses brutes de l’API. |
| `core` | Stocker les données propres de référence. |
| `staging` | Préparer les données avec les vues dbt. |
| `marts` | Regrouper les données destinées aux indicateurs dans des tables dbt. |

Metabase lit uniquement les tables de `marts`.

## Parcours

- **J1 — Comprendre.** Explore l’API, modélise la cible, extrais les données vers `raw`, puis valide-les et nettoie-les.
- **J2 — Charger.** Alimente `core` par un upsert idempotent et réconcilie les résultats avec la source. Lorsque le site évolue, adapte ta collecte pour la rendre incrémentale.
- **J3 — Exploiter.** Construis les marts dbt, rédige le rapport de migration et présente les indicateurs dans Metabase. Termine par l’examen écrit.

## Règles

- Ne commite jamais `.env` ni une clé.
- Extrais uniquement les champs nécessaires. Justifie chacun dans ton journal.
- Conserve chaque donnée rejetée avec son motif.
- L’IA peut écrire le code. **Toi**, tu décides et tu justifies tes choix.

## Journal de décisions

À chaque choix, consigne les options envisagées, ta justification et la conséquence dans ton [journal de décisions](JOURNAL_DECISIONS.md).

## Livrable et évaluation

Rends ce dépôt en fin de semaine. Il compte pour 25 % de ta note. L’examen écrit individuel comporte des questions ouvertes et compte pour 75 %. Il n’y a pas de soutenance.

## Plan B

Si la boutique est indisponible, consulte le [plan B](plan-b/README.md).

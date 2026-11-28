-- Couches de la chaîne de données
CREATE SCHEMA IF NOT EXISTS raw;      -- réponses brutes de l'API
CREATE SCHEMA IF NOT EXISTS core;     -- données propres de référence
CREATE SCHEMA IF NOT EXISTS staging;  -- vues dbt
CREATE SCHEMA IF NOT EXISTS marts;    -- tables dbt pour Metabase

-- Rôle de lecture pour Metabase : les marts, et rien d'autre
CREATE ROLE lecteur LOGIN PASSWORD 'lecteur';
DO $$
BEGIN
  EXECUTE format('GRANT CONNECT ON DATABASE %I TO lecteur', current_database());
END
$$;
GRANT USAGE ON SCHEMA marts TO lecteur;
ALTER DEFAULT PRIVILEGES IN SCHEMA marts GRANT SELECT ON TABLES TO lecteur;

import argparse
import importlib
import sys

ETAPES = ["collecte", "validation", "nettoyage", "chargement", "reconciliation"]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Exécute une ou toutes les étapes.")
    parser.add_argument("etape", choices=ETAPES + ["tout"], default="tout", nargs="?")
    args = parser.parse_args(argv)
    for etape in ETAPES if args.etape == "tout" else [args.etape]:
        nom_module = f"mcb_data.{etape}"
        try:
            module = importlib.import_module(nom_module)
        except ModuleNotFoundError as exc:
            if exc.name != nom_module:
                raise
            print(
                f"Étape « {etape} » pas encore écrite : "
                f"crée src/mcb_data/{etape}.py avec une fonction main().",
                file=sys.stderr,
            )
            sys.exit(2)
        try:
            module.main()
        except NotImplementedError:
            print(
                f"Étape « {etape} » pas encore écrite : "
                f"complète les fonctions de src/mcb_data/{etape}.py.",
                file=sys.stderr,
            )
            sys.exit(2)


if __name__ == "__main__":
    main()

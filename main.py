import argparse
import logging
import sys
from pathlib import Path

from app.config import load_config, Settings
from app.api import SpoonacularClient
from app.core import RecipeFinder
from app.utils import display_recipes


def setup_logging(debug: bool = False) -> None:
    """
    Configure the root logger.
    """
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def parse_args() -> argparse.Namespace:
    """
    Define and parse command‑line arguments.
    """
    parser = argparse.ArgumentParser(
        description="Find recipes based on available ingredients."
    )
    parser.add_argument(
        "ingredients",
        nargs="+",
        help="List of ingredients you have (e.g., tomato cheese basil)",
    )
    parser.add_argument(
        "-n",
        "--number",
        type=int,
        default=5,
        help="Maximum number of recipes to return (default: 5)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable debug output",
    )
# noticed this could be clearer
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    setup_logging(debug=args.verbose)
    logger = logging.getLogger(__name__)

    config_path = Path(__file__).parent / "config.yaml"
    if not config_path.is_file():
        logger.error("Configuration file %s not found.", config_path)
        return 1

    try:
        settings: Settings = load_config(str(config_path))
    except Exception as exc:
        logger.exception("Failed to load configuration")
        return 1

    client = SpoonacularClient(settings)
    finder = RecipeFinder(client)

    try:
        recipes = finder.find(args.ingredients, limit=args.number)
        if not recipes:
            logger.info("No recipes found for the given ingredients.")
            return 0
        display_recipes(recipes)
        return 0
    except Exception as exc:
        logger.error("An unexpected error occurred: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
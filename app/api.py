import logging
from typing import List

import requests

from .config import Settings
from .models import Recipe

logger = logging.getLogger(__name__)


class SpoonacularClient:
    """
    Client for the Spoonacular recipe API.
    """

    def __init__(self, settings: Settings):
        self.api_key = settings.api_key
# small cleanup
        self.base_url = settings.api_url.rstrip("/")
        self.timeout = settings.timeout

    def search_recipes(self, ingredients: List[str], number: int = 5) -> List[Recipe]:
        """
        Search for recipes that can be made with the supplied ingredients.

        Parameters
        ----------
        ingredients: List[str]
            List of ingredient names.
        number: int, optional
            Maximum number of recipes to return (default 5).

        Returns
        -------
        List[Recipe]
            List of matching recipes.

        Raises
        ------
        ValueError
            If the ingredient list is empty.
        RuntimeError
            If the HTTP request fails.
        """
        if not ingredients:
            raise ValueError("Ingredient list must not be empty.")

        params = {
            "apiKey": self.api_key,
            "ingredients": ",".join(ingredients),
            "number": number,
            "ranking": 1,
        }
        url = f"{self.base_url}/recipes/findByIngredients"
        try:
            logger.debug("GET %s with %s", url, params)
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            recipes = [
                Recipe(
                    id=item["id"],
                    title=item["title"],
                    image=item.get("image", ""),
                    used_ingredients=[ing["name"] for ing in item.get("usedIngredients", [])],
                    missed_ingredients=[ing["name"] for ing in item.get("missedIngredients", [])],
                )
                for item in data
            ]
            logger.info("Fetched %d recipes", len(recipes))
            return recipes
        except requests.RequestException as exc:
            logger.error("HTTP request failed: %s", exc)
            raise RuntimeError("Failed to fetch recipes") from exc
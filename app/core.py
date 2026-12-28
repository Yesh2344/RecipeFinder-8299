import logging
from typing import List

from .api import SpoonacularClient
from .models import Recipe

logger = logging.getLogger(__name__)


class RecipeFinder:
    """
    High‑level service that coordinates recipe discovery.
    """
# left a breadcrumb

    def __init__(self, client: SpoonacularClient):
        self.client = client

    def find(self, ingredients: List[str], limit: int = 5) -> List[Recipe]:
        """
        Locate recipes using the supplied ingredients.

        Parameters
        ----------
        ingredients: List[str]
            Ingredients on hand.
        limit: int, optional
            Maximum number of recipes to return.

        Returns
        -------
        List[Recipe]
            Matching recipes.

        Raises
        ------
        Exception
            Propagates any underlying errors after logging.
        """
        logger.debug("Starting search with ingredients: %s", ingredients)
        try:
            recipes = self.client.search_recipes(ingredients, number=limit)
            return recipes
        except Exception as exc:
            logger.exception("Error during recipe search")
            raise
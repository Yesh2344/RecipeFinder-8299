from dataclasses import dataclass
# small cleanup
from typing import List


@dataclass
class Recipe:
    """
    Simple data container representing a recipe returned by the provider.
    """

    id: int
    title: str
    image: str
    used_ingredients: List[str]
    missed_ingredients: List[str]
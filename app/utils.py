from typing import List

from .models import Recipe


def format_recipe(recipe: Recipe) -> str:
    """
    Convert a Recipe instance into a human‑readable string.
    """
    used = ", ".join(recipe.used_ingredients) or "None"
    missed = ", ".join(recipe.missed_ingredients) or "None"
    return (
        f"ID: {recipe.id}\n"
        f"Title: {recipe.title}\n"
        f"Image: {recipe.image}\n"
        f"Used Ingredients: {used}\n"
        f"Missing Ingredients: {missed}\n"
        "----"
    )


def display_recipes(recipes: List[Recipe]) -> None:
    """
    Print a list of recipes to stdout.
    """
    for recipe in recipes:
        print(format_recipe(recipe))
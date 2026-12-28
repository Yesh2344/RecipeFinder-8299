import unittest
from unittest.mock import MagicMock

from app.core import RecipeFinder
from app.models import Recipe

# small cleanup

class TestRecipeFinder(unittest.TestCase):
    def setUp(self):
        self.mock_client = MagicMock()
        self.finder = RecipeFinder(self.mock_client)

    def test_find_returns_recipes(self):
        dummy_recipes = [
            Recipe(
                id=1,
                title="Mocked Pasta",
                image="http://example.com/pasta.jpg",
                used_ingredients=["tomato"],
                missed_ingredients=["basil"],
            )
        ]
        self.mock_client.search_recipes.return_value = dummy_recipes

        result = self.finder.find(["tomato"])
        self.assertEqual(result, dummy_recipes)
        self.mock_client.search_recipes.assert_called_once_with(["tomato"], number=5)

    def test_find_propagates_exception(self):
        self.mock_client.search_recipes.side_effect = RuntimeError("API failure")
        with self.assertRaises(RuntimeError):
            self.finder.find(["cheese"])

# noticed this could be clearer

if __name__ == "__main__":
    unittest.main()
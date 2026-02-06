from lib.recipe_repository import RecipeRepository
from lib.recipe import Recipe


def test_all(db_connection):
    db_connection.seed("seeds/recipes.sql")
    repository = RecipeRepository(db_connection)

    assert repository.all() == [
        Recipe(1, 'Lasagne', 100, 4),
        Recipe(2, 'Burgers', 20, 3),
        Recipe(3, 'Apple and Blackberry Crumble & Custard', 40, 5)

    ]

def test_find(db_connection):
    db_connection.seed("seeds/recipes.sql")
    repository = RecipeRepository(db_connection)

    assert repository.find(1) == [
        Recipe(1, 'Lasagne', 100, 4)
    ]
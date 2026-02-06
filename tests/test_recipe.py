from lib.recipe import Recipe

def test_recipe_constructs():
    recipe = Recipe(1, "Lasagne", 100, 4)
    assert recipe.id == 1
    assert recipe.name == "Lasagne"
    assert recipe.avg_cooking_time == 100
    assert recipe.rating == 4

def test_recipes_are_equal():
    recipe1 = Recipe(1, "Lasagne", 100, 4)
    recipe2 = Recipe(1, "Lasagne", 100, 4)
    assert recipe1 == recipe2


from lib.recipe import Recipe

class RecipeRepository:
    def __init__(self, connection):
        self.connection = connection

    def all(self):
        rows = self.connection.execute("SELECT * FROM recipes")
        return [Recipe(row["id"], row["name"], row["avg_cooking_time"], row["rating"]) for row in rows]
    
    def find(self, recipe_id):
        rows = self.connection.execute("SELECT * FROM recipes WHERE id = %s", [recipe_id])
        row = rows[0]
        return [Recipe(row["id"], row["name"], row["avg_cooking_time"], row["rating"])]
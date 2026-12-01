import sqlite3
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from app import database


class TestRecipesDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_database_path = Path(self.temp_dir.name) / "test_assistant.db"

        @contextmanager
        def test_connection():
            connection = sqlite3.connect(self.test_database_path)
            try:
                yield connection
                connection.commit()
            except Exception:
                connection.rollback()
                raise
            finally:
                connection.close()

        self.connection_patcher = patch.object(
            database,
            "get_connection",
            test_connection,
        )
        self.connection_patcher.start()

        database.initialize_recipes_table()

    def tearDown(self):
        self.connection_patcher.stop()
        self.temp_dir.cleanup()

    def test_initialize_creates_recipes_table(self):
        with database.get_connection() as connection:
            columns = connection.execute(
                "PRAGMA table_info(recipes)"
            ).fetchall()

        column_names = [column[1] for column in columns]

        expected_columns = [
            "id",
            "name",
            "category",
            "ingredients",
            "preparation",
            "prep_time_minutes",
            "servings",
            "notes",
            "photo_path",
        ]

        for column in expected_columns:
            self.assertIn(column, column_names)

    def test_add_and_get_recipe(self):
        database.add_recipe(
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="2 ovos\n200 ml de leite\n100 g de farinha",
            preparation="Misturar os ingredientes e cozinhar numa frigideira.",
            prep_time_minutes=20,
            servings=2,
            notes="Servir com fruta.",
        )

        recipes = database.get_recipes()

        self.assertEqual(len(recipes), 1)

        recipe = recipes[0]

        self.assertEqual(recipe[1], "Panquecas")
        self.assertEqual(recipe[2], "Pequeno-almoço")
        self.assertEqual(
            recipe[3],
            "2 ovos\n200 ml de leite\n100 g de farinha",
        )
        self.assertEqual(
            recipe[4],
            "Misturar os ingredientes e cozinhar numa frigideira.",
        )
        self.assertEqual(recipe[5], 20)
        self.assertEqual(recipe[6], 2)
        self.assertEqual(recipe[7], "Servir com fruta.")

    def test_get_recipe_by_id(self):
        database.add_recipe(
            name="Bolo de Chocolate",
            category="Sobremesa",
            ingredients="Chocolate, ovos e farinha",
            preparation="Misturar e levar ao forno.",
            prep_time_minutes=60,
            servings=8,
            notes="",
        )

        recipe_id = database.get_recipes()[0][0]

        recipe = database.get_recipe(recipe_id)

        self.assertIsNotNone(recipe)
        self.assertEqual(recipe[0], recipe_id)
        self.assertEqual(recipe[1], "Bolo de Chocolate")
        self.assertEqual(recipe[2], "Sobremesa")


    def test_add_recipe_with_photo_path(self):
        photo_path = "data/recipes/1.jpg"

        database.add_recipe(
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="Ovos, leite e farinha",
            preparation="Misturar e cozinhar.",
            photo_path=photo_path,
        )

        recipe = database.get_recipes()[0]

        self.assertEqual(recipe[8], photo_path)


    def test_update_recipe_photo_path(self):
        database.add_recipe(
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="Ingredientes",
            preparation="Preparação",
            photo_path="data/recipes/old.jpg",
        )

        recipe_id = database.get_recipes()[0][0]

        database.update_recipe(
            recipe_id=recipe_id,
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="Ingredientes",
            preparation="Preparação",
            photo_path="data/recipes/new.jpg",
        )

        recipe = database.get_recipe(recipe_id)

        self.assertEqual(recipe[8], "data/recipes/new.jpg")



    def test_migration_adds_photo_path_to_existing_table(self):
        with database.get_connection() as connection:
            connection.execute("DROP TABLE recipes")

            connection.execute("""
                CREATE TABLE recipes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    ingredients TEXT NOT NULL,
                    preparation TEXT NOT NULL,
                    prep_time_minutes INTEGER,
                    servings INTEGER,
                    notes TEXT
                )
            """)

            connection.execute("""
                INSERT INTO recipes (
                    name,
                    category,
                    ingredients,
                    preparation,
                    notes
                )
                VALUES (
                    'Receita antiga',
                    'Outros',
                    'Ingredientes',
                    'Preparação',
                    ''
                )
            """)

        database.initialize_recipes_table()

        recipe = database.get_recipes()[0]

        self.assertEqual(recipe[1], "Receita antiga")
        self.assertIsNone(recipe[8])


    def test_get_recipes_orders_by_name(self):
        database.add_recipe(
            name="Zebra Cake",
            category="Sobremesa",
            ingredients="Ingredientes",
            preparation="Preparação",
        )

        database.add_recipe(
            name="Arroz Doce",
            category="Sobremesa",
            ingredients="Ingredientes",
            preparation="Preparação",
        )

        database.add_recipe(
            name="Bolo de Chocolate",
            category="Sobremesa",
            ingredients="Ingredientes",
            preparation="Preparação",
        )

        recipes = database.get_recipes()

        self.assertEqual(
            [recipe[1] for recipe in recipes],
            [
                "Arroz Doce",
                "Bolo de Chocolate",
                "Zebra Cake",
            ],
        )

    def test_update_recipe(self):
        database.add_recipe(
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="Ingredientes antigos",
            preparation="Preparação antiga",
            prep_time_minutes=15,
            servings=2,
            notes="Notas antigas",
        )

        recipe_id = database.get_recipes()[0][0]

        database.update_recipe(
            recipe_id=recipe_id,
            name="Panquecas de Banana",
            category="Snack",
            ingredients="Banana, ovos e farinha",
            preparation="Misturar e cozinhar.",
            prep_time_minutes=25,
            servings=3,
            notes="Nova receita.",
        )

        recipe = database.get_recipe(recipe_id)

        self.assertEqual(recipe[1], "Panquecas de Banana")
        self.assertEqual(recipe[2], "Snack")
        self.assertEqual(recipe[3], "Banana, ovos e farinha")
        self.assertEqual(recipe[4], "Misturar e cozinhar.")
        self.assertEqual(recipe[5], 25)
        self.assertEqual(recipe[6], 3)
        self.assertEqual(recipe[7], "Nova receita.")

    def test_delete_recipe(self):
        database.add_recipe(
            name="Panquecas",
            category="Pequeno-almoço",
            ingredients="Ingredientes",
            preparation="Preparação",
        )

        recipe_id = database.get_recipes()[0][0]

        database.delete_recipe(recipe_id)

        self.assertEqual(database.get_recipes(), [])
        self.assertIsNone(database.get_recipe(recipe_id))

    def test_add_recipe_with_optional_fields_empty(self):
        database.add_recipe(
            name="Salada",
            category="Almoço/Jantar",
            ingredients="Alface e tomate",
            preparation="Misturar os ingredientes.",
        )

        recipe = database.get_recipes()[0]

        self.assertIsNone(recipe[5])
        self.assertIsNone(recipe[6])
        self.assertEqual(recipe[7], "")


if __name__ == "__main__":
    unittest.main()
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "assistant.db"

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def initialize_database():
    initialize_future_features_table()
    initialize_warranties_table()
    initialize_recipes_table()

# Warranties
def initialize_warranties_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS warranties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                purchase_date TEXT NOT NULL,
                warranty_years INTEGER NOT NULL
            )
        """)

def add_warranty(product_name, purchase_date, warranty_years):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO warranties
                (product_name, purchase_date, warranty_years)
            VALUES (?, ?, ?)
            """,
            (product_name, purchase_date, warranty_years),
        )


def get_warranties():
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT id, product_name, purchase_date, warranty_years
            FROM warranties
            ORDER BY purchase_date DESC
            """
        ).fetchall()

def delete_warranty(warranty_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM warranties WHERE id = ?",
            (warranty_id,),
        )

def update_warranty_field(warranty_id, field, value):
    # Only allow these database columns to be updated.
    allowed_fields = {
        "product_name",
        "purchase_date",
        "warranty_years",
    }

    if field not in allowed_fields:
        raise ValueError(f"Unsupported warranty field: {field}")

    with get_connection() as connection:
        connection.execute(
            f"UPDATE warranties SET {field} = ? WHERE id = ?",
            (value, warranty_id),
        )


# Future Features
def initialize_future_features_table():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS future_features (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                feature_name TEXT NOT NULL,
                description TEXT NOT NULL,
                target_page TEXT NOT NULL DEFAULT 'Global'
            )
        """)

        # Check whether an existing database already has
        # the target_page column.
        columns = connection.execute(
            "PRAGMA table_info(future_features)"
        ).fetchall()

        column_names = [
            column[1]
            for column in columns
        ]

        if "target_page" not in column_names:

            connection.execute("""
                ALTER TABLE future_features
                ADD COLUMN target_page TEXT
                NOT NULL DEFAULT 'Global'
            """)



def add_future_feature(
    feature_name,
    description,
    target_page,
):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO future_features
                (feature_name, description, target_page)
            VALUES (?, ?, ?)
            """,
            (
                feature_name,
                description,
                target_page,
            ),
        )


def get_future_features():
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                id,
                feature_name,
                description,
                target_page
            FROM future_features
            ORDER BY id DESC
            """
        ).fetchall()


def update_future_feature(
    feature_id,
    feature_name,
    description,
    target_page,
):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE future_features
            SET
                feature_name = ?,
                description = ?,
                target_page = ?
            WHERE id = ?
            """,
            (
                feature_name,
                description,
                target_page,
                feature_id,
            ),
        )


def delete_future_feature(feature_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM future_features WHERE id = ?",
            (feature_id,),
        )

# Recipes


def initialize_recipes_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS recipes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                ingredients TEXT NOT NULL,
                preparation TEXT NOT NULL,
                prep_time_minutes INTEGER,
                servings INTEGER,
                notes TEXT,
                photo_path TEXT
            )
        """)

        # Migração para bases de dados que já possuem a tabela recipes.
        columns = connection.execute(
            "PRAGMA table_info(recipes)"
        ).fetchall()

        column_names = [
            column[1]
            for column in columns
        ]

        if "photo_path" not in column_names:
            connection.execute("""
                ALTER TABLE recipes
                ADD COLUMN photo_path TEXT
            """)



def add_recipe(
    name,
    category,
    ingredients,
    preparation,
    prep_time_minutes=None,
    servings=None,
    notes="",
    photo_path=None,
):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO recipes (
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path,
            ),
        )



def get_recipes():
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                id,
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path
            FROM recipes
            ORDER BY name COLLATE NOCASE ASC
            """
        ).fetchall()



def get_recipe(recipe_id):
    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                id,
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path
            FROM recipes
            WHERE id = ?
            """,
            (recipe_id,),
        ).fetchone()



def update_recipe(
    recipe_id,
    name,
    category,
    ingredients,
    preparation,
    prep_time_minutes=None,
    servings=None,
    notes="",
    photo_path=None,
):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE recipes
            SET
                name = ?,
                category = ?,
                ingredients = ?,
                preparation = ?,
                prep_time_minutes = ?,
                servings = ?,
                notes = ?,
                photo_path = ?
            WHERE id = ?
            """,
            (
                name,
                category,
                ingredients,
                preparation,
                prep_time_minutes,
                servings,
                notes,
                photo_path,
                recipe_id,
            ),
        )


def delete_recipe(recipe_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM recipes WHERE id = ?",
            (recipe_id,),
        )
import sqlite3
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from app import database


class TestWarrantyDatabase(unittest.TestCase):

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
        database.initialize_warranties_table()

    def tearDown(self):
        self.connection_patcher.stop()
        self.temp_dir.cleanup()

    def test_initialize_creates_warranties_table(self):
        with database.get_connection() as connection:
            columns = connection.execute(
                "PRAGMA table_info(warranties)"
            ).fetchall()

        column_names = [column[1] for column in columns]

        self.assertIn("id", column_names)
        self.assertIn("product_name", column_names)
        self.assertIn("purchase_date", column_names)
        self.assertIn("warranty_years", column_names)

    def test_add_and_get_warranty(self):
        database.add_warranty(
            "Laptop",
            "2025-01-15",
            3,
        )

        warranties = database.get_warranties()

        self.assertEqual(len(warranties), 1)
        self.assertEqual(
            warranties[0][1:],
            ("Laptop", "2025-01-15", 3),
        )

    def test_get_warranties_orders_by_purchase_date_descending(self):
        database.add_warranty("Produto antigo", "2023-01-10", 2)
        database.add_warranty("Produto recente", "2025-06-20", 3)

        warranties = database.get_warranties()

        self.assertEqual(
            [warranty[1] for warranty in warranties],
            ["Produto recente", "Produto antigo"],
        )

    def test_update_warranty_field(self):
        database.add_warranty("Laptop", "2025-01-15", 2)
        warranty_id = database.get_warranties()[0][0]

        database.update_warranty_field(
            warranty_id,
            "warranty_years",
            5,
        )

        updated_warranty = database.get_warranties()[0]
        self.assertEqual(updated_warranty[3], 5)

    def test_delete_warranty(self):
        database.add_warranty("Laptop", "2025-01-15", 2)
        warranty_id = database.get_warranties()[0][0]

        database.delete_warranty(warranty_id)

        self.assertEqual(database.get_warranties(), [])

    def test_update_rejects_unsupported_field(self):
        database.add_warranty("Laptop", "2025-01-15", 2)
        warranty_id = database.get_warranties()[0][0]

        with self.assertRaises(ValueError):
            database.update_warranty_field(
                warranty_id,
                "id",
                999,
            )


if __name__ == "__main__":
    unittest.main()

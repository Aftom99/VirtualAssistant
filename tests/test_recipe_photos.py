
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PySide6.QtGui import QImage

from app import recipe_photos


class TestRecipePhotos(unittest.TestCase):

    def setUp(self):
        self.project_root = Path(recipe_photos.__file__).resolve().parent.parent

        self.temp_directory = tempfile.TemporaryDirectory(
            dir=self.project_root
        )

        self.photo_directory = Path(self.temp_directory.name)

        self.source_image = self.photo_directory / "test_image.png"

        image = QImage(200, 100, QImage.Format.Format_RGB32)
        image.fill(0xFF0000)

        image.save(str(self.source_image), "PNG")

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_save_recipe_photo(self):
        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            saved_path = recipe_photos.save_recipe_photo(
                str(self.source_image)
            )

        saved_file = self.project_root / saved_path

        self.assertTrue(saved_file.exists())
        self.assertEqual(saved_file.suffix.lower(), ".png")

    def test_saved_photo_has_unique_filename(self):
        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            first_path = recipe_photos.save_recipe_photo(
                str(self.source_image)
            )

            second_path = recipe_photos.save_recipe_photo(
                str(self.source_image)
            )

        self.assertNotEqual(first_path, second_path)

    def test_resolve_recipe_photo(self):
        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            saved_path = recipe_photos.save_recipe_photo(
                str(self.source_image)
            )

        resolved_path = recipe_photos.resolve_recipe_photo(saved_path)

        self.assertIsNotNone(resolved_path)
        self.assertTrue(resolved_path.exists())

    def test_resolve_missing_photo_returns_none(self):
        result = recipe_photos.resolve_recipe_photo(
            "data/recipes/nonexistent.jpg"
        )

        self.assertIsNone(result)

    def test_delete_recipe_photo(self):
        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            saved_path = recipe_photos.save_recipe_photo(
                str(self.source_image)
            )

            result = recipe_photos.delete_recipe_photo(saved_path)

        self.assertTrue(result)
        self.assertFalse((self.project_root / saved_path).exists())

    def test_delete_photo_outside_managed_directory_is_blocked(self):
        external_file = self.project_root / "README.md"

        result = recipe_photos.delete_recipe_photo(
            str(external_file)
        )

        self.assertFalse(result)
        self.assertTrue(external_file.exists())

    def test_invalid_extension_is_rejected(self):
        invalid_file = self.photo_directory / "invalid.txt"
        invalid_file.write_text("not an image")

        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            with self.assertRaises(ValueError):
                recipe_photos.save_recipe_photo(
                    str(invalid_file)
                )

    def test_missing_source_file(self):
        missing_file = self.photo_directory / "missing.png"

        with patch(
            "app.recipe_photos.get_recipes_photo_directory",
            return_value=self.photo_directory,
        ):
            with self.assertRaises(FileNotFoundError):
                recipe_photos.save_recipe_photo(
                    str(missing_file)
                )


if __name__ == "__main__":
    unittest.main()

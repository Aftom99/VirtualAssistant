
from pathlib import Path
from uuid import uuid4

from PySide6.QtGui import QImage
from PySide6.QtCore import Qt


# Extensões de imagem aceites
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

# Dimensão máxima das fotografias guardadas
MAX_IMAGE_SIZE = 1600


def get_recipes_photo_directory() -> Path:
    """
    Devolve a pasta onde a aplicação guarda as fotografias das receitas.
    Cria a pasta caso ainda não exista.
    """
    project_root = Path(__file__).resolve().parent.parent
    photo_directory = project_root / "data" / "recipes"

    photo_directory.mkdir(parents=True, exist_ok=True)

    return photo_directory


def save_recipe_photo(source_path: str) -> str:
    """
    Guarda uma fotografia selecionada pelo utilizador.

    - Valida a extensão.
    - Verifica se a imagem é válida.
    - Redimensiona imagens demasiado grandes.
    - Cria um nome de ficheiro único.
    - Guarda a imagem na pasta gerida pela aplicação.

    Devolve o caminho relativo da fotografia.
    """

    source = Path(source_path)

    if not source.exists() or not source.is_file():
        raise FileNotFoundError("O ficheiro da fotografia não foi encontrado.")

    extension = source.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            "Formato de imagem não suportado. "
            "Utiliza JPG, JPEG, PNG ou WEBP."
        )

    image = QImage(str(source))

    if image.isNull():
        raise ValueError("Não foi possível carregar a imagem selecionada.")

    # Redimensionar apenas se ultrapassar a dimensão máxima.
    if image.width() > MAX_IMAGE_SIZE or image.height() > MAX_IMAGE_SIZE:
        image = image.scaled(
            MAX_IMAGE_SIZE,
            MAX_IMAGE_SIZE,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )

    photo_directory = get_recipes_photo_directory()

    unique_filename = f"{uuid4().hex}{extension}"
    destination = photo_directory / unique_filename

    image_format = extension.lstrip(".")

    if image_format == "jpg":
        image_format = "jpeg"

    if not image.save(str(destination), image_format.upper()):
        raise OSError("Não foi possível guardar a fotografia.")

    # Guardamos um caminho relativo, para facilitar a portabilidade da aplicação.
    project_root = Path(__file__).resolve().parent.parent

    relative_path = destination.relative_to(project_root)

    return str(relative_path)


def resolve_recipe_photo(photo_path: str | None) -> Path | None:
    """
    Converte o caminho relativo da base de dados
    para um caminho absoluto.

    Devolve None se não existir caminho ou ficheiro.
    """

    if not photo_path:
        return None

    project_root = Path(__file__).resolve().parent.parent

    photo_file = project_root / photo_path

    if not photo_file.exists() or not photo_file.is_file():
        return None

    return photo_file


def delete_recipe_photo(photo_path: str | None) -> bool:
    """
    Elimina uma fotografia apenas se estiver dentro da pasta
    de fotografias gerida pela aplicação.

    Devolve True se eliminou o ficheiro.
    """

    if not photo_path:
        return False

    project_root = Path(__file__).resolve().parent.parent

    photo_directory = get_recipes_photo_directory().resolve()
    photo_file = (project_root / photo_path).resolve()

    # Segurança: impedir a eliminação de ficheiros fora da pasta de receitas.
    try:
        photo_file.relative_to(photo_directory)
    except ValueError:
        return False

    if not photo_file.exists() or not photo_file.is_file():
        return False

    photo_file.unlink()

    return True

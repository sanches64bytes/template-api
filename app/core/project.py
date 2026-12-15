import tomllib

from typing  import Any
from pathlib import Path

from .i18n import gettext as _

def load_pyproject(
    path: Path = Path("pyproject.toml")
) -> dict[str, Any] | None:
    """Carrega as configurações do projeto a partir do arquivo pyproject.toml."""
    if not path.exists():
        raise FileNotFoundError(_("Arquivo pyproject.toml não encontrado."))
    with path.open("rb") as file:
        return tomllib.load(file)
from .project import load_pyproject


__version__ = load_pyproject()["project"]["version"]

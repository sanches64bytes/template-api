#!/usr/bin/env python
"""Ponto de entrada da CLI, que executa comandos a partir dos argumentos do terminal."""

from app import cli
from app.routers.api import api

__all__ = ("cli", "api")


def main():
    cli.app()


if __name__ == "__main__":
    main()

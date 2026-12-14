#!/usr/bin/env python
"""Ponto de entrada da CLI, que executa comandos a partir dos argumentos do terminal."""
import cli

from routers.api import api


if __name__ == "__main__":
    cli.app()
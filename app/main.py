#!/usr/bin/env python
"""Ponto de entrada da CLI, que executa comandos a partir dos argumentos do terminal."""

import sys

from routers.api import api
from app.cli.commands import execute_from_command_line


def main():
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
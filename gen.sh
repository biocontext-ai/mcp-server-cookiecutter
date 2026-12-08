#!/bin/bash
# Generate a test project from the local template into ./temp

cd "$(dirname "${BASH_SOURCE[0]}")" && uv run --no-project --with cookiecutter python gen.py

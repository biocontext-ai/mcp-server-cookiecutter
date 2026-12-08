#!/bin/bash
# Helper script to create a new project from the local template

TEMPLATE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="${1:-.}"

echo "Creating new MCP server project..."
echo "Template: $TEMPLATE_DIR"
echo "Output directory: $OUTPUT_DIR"
echo ""

uv run --with cookiecutter cookiecutter "$TEMPLATE_DIR" --output-dir="$OUTPUT_DIR"

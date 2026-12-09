import pytest
from fastmcp import Client

import {{cookiecutter.__package_name_underscore}}


def test_package_has_version():
    """Testing package version exist."""
    assert {{cookiecutter.__package_name_underscore}}.__version__ is not None


@pytest.mark.asyncio
async def test_mcp_server():
    """Testing MCP server."""
    async with Client({{cookiecutter.__package_name_underscore}}.mcp) as client:
        result = await client.call_tool("greet", {"name": "test"})
        assert result.data == "Hello, test!"

from {{cookiecutter.__package_name_underscore}}.mcp import mcp


@mcp.tool
def greet(name: str) -> str:
    """Greeting function.

    Parameters
    ----------
    name : str
        Name of person to greet.

    Returns
    -------
    str
        Greetings.
    """
    return f"Hello, {name}!"

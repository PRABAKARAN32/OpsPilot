from mcp.server.fastmcp import FastMCP

mcp = FastMCP("OpsPilot", host="0.0.0.0", port=8001)


@mcp.tool()
def hello() -> str:
    """Simple test tool."""
    return "Hello from OpsPilot MCP!"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
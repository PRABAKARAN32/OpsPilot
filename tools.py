from mcp.server.fastmcp import FastMCP

def register_tools(mcp: FastMCP):
    @mcp.tool()
    def hello() -> str:
        """Simple test tool."""
        return "Hello from OpsPilot MCP!"
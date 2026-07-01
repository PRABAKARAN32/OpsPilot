from mcp.server.fastmcp import FastMCP
from tools import register_tools

mcp = FastMCP("OpsPilot", host="0.0.0.0", port=8001)


from system.tools import register as register_system

register_system(mcp)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
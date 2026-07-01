from mcp.server.fastmcp import FastMCP

from .service import system_service


def register(mcp: FastMCP):

    @mcp.tool()
    def check_cpu_usage():

        """
        Returns current CPU usage.
        """

        return system_service.check_cpu_usage()
from mcp.server.fastmcp import FastMCP

from .service import system_service


def register(mcp: FastMCP):

    @mcp.tool()
    def get_cpu_usage():

        """
        Returns current CPU usage.
        """

        return system_service.get_cpu_usage()
    
    @mcp.tool()
    def get_memory_usage():

        """
        Returns current memory usage.
        """

        return system_service.get_memory_usage()
    
    @mcp.tool()
    def get_disk_usage():

        """
        Returns current disk usage.
        """

        return system_service.get_disk_usage()
    
    @mcp.tool()
    def get_uptime():

        """
        Returns system uptime in seconds.
        """

        return system_service.get_uptime()
    
    @mcp.tool()
    def get_top_processes(limit: int = 10) -> dict:
        """
        Returns the top running processes sorted by CPU usage.
        """
        return system_service.get_top_processes(limit=limit)
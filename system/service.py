import psutil
import time


class SystemService:

    def get_cpu_usage(self):

        return {
            "cpu_usage_percent": psutil.cpu_percent(interval=1)
        }

    def get_memory_usage(self):

        memory = psutil.virtual_memory()

        return {
            "total_gb": round(memory.total / (1024**3), 2),
            "used_gb": round(memory.used / (1024**3), 2),
            "available_gb": round(memory.available / (1024**3), 2),
            "usage_percent": memory.percent,
        }

    def get_disk_usage(self):

        disk = psutil.disk_usage("/")

        return {
            "total_gb": round(disk.total / (1024**3), 2),
            "used_gb": round(disk.used / (1024**3), 2),
            "free_gb": round(disk.free / (1024**3), 2),
            "usage_percent": disk.percent,
        }

    def get_uptime(self):

        uptime_seconds = time.time() - psutil.boot_time()

        return {
            "uptime_seconds": int(uptime_seconds)
        }
    
    def get_top_processes(self,limit=10):
        
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        # Sort by CPU usage and limit the number of processes returned
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)

        return {
            "total_processes": len(processes),
            "top_processes": processes[:limit]
            }


system_service = SystemService()
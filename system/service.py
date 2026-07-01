import psutil


class SystemService:

    def check_cpu_usage(self):

        return {
            "cpu_usage": psutil.cpu_percent(interval=1)
        }


system_service = SystemService()
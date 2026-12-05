import psutil
from datetime import datetime

def citeste_parametrii():
   disc = psutil.disk_usage('/')
   return {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "cpu": psutil.cpu_percent(interval=None),
        "ram": psutil.virtual_memory().percent,
        "disk_percent": disc.percent,
        "disk_free_gb": round(disc.free / (1024 ** 3), 1),
        "disk_total_gb": round(disc.total / (1024 ** 3), 1),
    }

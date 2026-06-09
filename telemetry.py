import psutil
from datetime import datetime

def get_system_status():
    status = []

    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_freq = psutil.cpu_freq()
    status.append(f"CPU: {cpu_percent}% (freq: {cpu_freq.current:.0f}MHz)")

    mem = psutil.virtual_memory()
    status.append(f"RAM: {mem.percent}% ({mem.used // (1024 ** 3)}GB/{mem.total // (1024 ** 3)}GB)")

    disk = psutil.disk_usage('/')
    status.append(f"Disk: {disk.percent}% free: {disk.free // (1024 ** 3)}GB")

    temps = psutil.sensors_temperatures()
    if temps:
        for sensor, entries in temps.items():
            if entries:
                status.append(f"Temp: {entries[0].current}°C")
                break

    net = psutil.net_io_counters()
    status.append(f"Network: ↓{net.bytes_recv // (1024 ** 2)}MB ↑{net.bytes_sent // (1024 ** 2)}MB")

    boot = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot
    status.append(f"Uptime: {str(uptime).split('.')[0]}")

    time = datetime.now()
    status.append(f"Date and time: {time}")

    try:
        import resource
        fds = resource.getrlimit(resource.RLIMIT_NOFILE)[0]
        status.append(f"Max FD: {fds}")
    except:
        pass

    users = psutil.users()
    status.append(f"Users: {users}")
    return " | ".join(status)

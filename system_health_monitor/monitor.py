import psutil
import datetime
from data_logger import log_data
from analysis import check_uptime, analyze_boot_time

def get_cpu_usage():
    """Returns the current CPU usage as a percentage."""
    return psutil.cpu_percent(interval=1)

def get_ram_usage():
    """Returns the RAM usage as a percentage."""
    return psutil.virtual_memory().percent

def get_disk_usage(path='/'):
    """Returns the disk usage as a percentage for a given path."""
    return psutil.disk_usage(path).percent

def get_boot_time():
    """Returns the system boot time as a datetime object."""
    boot_timestamp = psutil.boot_time()
    return datetime.datetime.fromtimestamp(boot_timestamp)

if __name__ == "__main__":
    cpu = get_cpu_usage()
    ram = get_ram_usage()
    disk = get_disk_usage()
    boot_time = get_boot_time()

    # Log the data
    log_data(cpu, ram, disk, boot_time)

    # Analyze the data
    uptime_recommendation = check_uptime(boot_time)
    boot_time_recommendation = analyze_boot_time()

    print("--- System Health Monitor ---")
    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {ram}%")
    print(f"Disk Usage: {disk}%")

    boot_time_str = boot_time.strftime('%Y-%m-%d %H:%M:%S')
    print(f"Boot Time: {boot_time_str}")
    print("-----------------------------")

    print("--- Recommendations ---")
    recommendations_found = False
    if uptime_recommendation:
        print(f"- {uptime_recommendation}")
        recommendations_found = True
    if boot_time_recommendation:
        print(f"- {boot_time_recommendation}")
        recommendations_found = True

    if not recommendations_found:
        print("No recommendations at this time.")
    print("-----------------------------")

    print("\nSystem health data has been logged.")

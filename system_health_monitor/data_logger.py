import json
import datetime
import os

LOG_FILE = "system_health_monitor/health_data.json"

def log_data(cpu_usage, ram_usage, disk_usage, boot_time):
    """Logs the system health data to a JSON file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Format boot_time as a string
    boot_time_str = boot_time.strftime('%Y-%m-%d %H:%M:%S')

    data_entry = {
        "timestamp": timestamp,
        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "disk_usage": disk_usage,
        "boot_time": boot_time_str
    }

    data = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            # handle empty file
            content = f.read()
            if content:
                try:
                    data = json.loads(content)
                except json.JSONDecodeError:
                    data = [] # File is corrupted, start fresh
            else:
                data = []

    # Ensure data is a list
    if not isinstance(data, list):
        data = []

    data.append(data_entry)

    with open(LOG_FILE, 'w') as f:
        json.dump(data, f, indent=4)

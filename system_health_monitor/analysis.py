import json
import datetime

LOG_FILE = "system_health_monitor/health_data.json"

def get_logged_data():
    """Reads the logged data from the JSON file."""
    try:
        with open(LOG_FILE, 'r') as f:
            content = f.read()
            if content:
                return json.loads(content)
            return []
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def check_uptime(boot_time):
    """Checks if the system has been up for more than 3 days."""
    uptime = datetime.datetime.now() - boot_time
    if uptime.days > 3:
        return f"System has been running for {uptime.days} days. A restart is recommended."
    return None

def analyze_boot_time():
    """
    Analyzes boot times to recommend disk replacement if they are increasing.

    NOTE: This is a placeholder for now. A full implementation requires measuring
    boot duration, which is a more complex task.
    """
    return None

import csv
import os
from datetime import datetime

LOG_FILE = os.path.join("logs", "activity_log.csv")

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

# Create CSV file with headers if it doesn’t exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Command", "Action", "Result"])

def log_command(command, action, result):
    """Logs every recognized voice command with action and result."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, command, action, result])

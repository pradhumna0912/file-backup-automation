import os
import shutil
import json
import time
from datetime import datetime

# Load configuration
with open("config.json") as f:
    config = json.load(f)

SOURCE = config["source_directory"]
BACKUP_DIR = config["backup_directory"]
RETENTION_DAYS = config["retention_days"]

# Create backup directory if not exists
os.makedirs(BACKUP_DIR, exist_ok=True)

# Timestamp for backup
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = os.path.join(BACKUP_DIR, f"backup_{timestamp}")

def backup_files():
    shutil.copytree(SOURCE, backup_path)
    print(f"Backup created at {backup_path}")

def cleanup_old_backups():
    now = time.time()
    for folder in os.listdir(BACKUP_DIR):
        folder_path = os.path.join(BACKUP_DIR, folder)
        if os.path.isdir(folder_path):
            age_days = (now - os.path.getmtime(folder_path)) / 86400
            if age_days > RETENTION_DAYS:
                shutil.rmtree(folder_path)
                print(f"Deleted old backup: {folder_path}")

if __name__ == "__main__":
    backup_files()
    cleanup_old_backups()

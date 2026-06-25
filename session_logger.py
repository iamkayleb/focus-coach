from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
import shutil
from typing import Optional
import json
import argparse
@dataclass
class Session:
    task_description: str
    started_at: str = field(default_factory=lambda: datetime.now().isoformat())
    ended_at: Optional[str] = None
    focus_quality: Optional[int] = None
    id: str = field(default_factory=lambda: datetime.now().strftime('%Y%m%d%H%M%S'))

def backup_corrupted_sessions_file(file_path: str, backup_folder: str = 'corrupted_backups') -> Path:
    """
    Backup the corrupted sessions.json file to a specified backup folder with a timestamp.

    Args:
        file_path (str): The path to the corrupted sessions.json file.
        backup_folder (str): The folder where the backup will be stored. Defaults to 'corrupted_backups'.

    Returns:
        Path: The path to the backup file.
    """
    # Implementation for backing up the corrupted sessions file
    file_path = Path(file_path)
    backup_folder = Path(backup_folder)

    backup_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    backup_file_name = f"{file_path.stem}_corrupted_{timestamp}{file_path.suffix}"
    backup_file_path = backup_folder / backup_file_name

    shutil.copy2(file_path, backup_file_path)
    return backup_file_path
def load_sessions(path):
    if not Path(path).exists():
            return []
    try:
        with open(path, 'r') as f:
            data = json.load(f)
            return data
    except json.JSONDecodeError:
          print(f"Warning: {path} is corrupted. Backing it up and starting fresh.")
          backup_corrupted_sessions_file(path)  # move backup logic here too
          return []

def save_sessions( sessions, path):
    with open(path, 'w') as f:
        json.dump(sessions, f, indent=2)

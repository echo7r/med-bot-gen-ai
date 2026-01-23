import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s')

list_of_files = [
    "src/__init__.py",
    "src/helper.py",
    "src/prompt.py",
    ".env",
    "requirements.txt",
    "setup.py",
    "app.py",
    "research/trials.ipynb"
]

for filepath in list_of_files:
    filepath = Path(filepath)

    # Create parent directories if needed
    if filepath.parent != Path("."):
        os.makedirs(filepath.parent, exist_ok=True)
        logging.info(f"creating directory: {filepath.parent}")

    # Create file safely
    if not filepath.exists():
        with open(filepath, "w") as f:
            pass
        logging.info(f"creating empty file: {filepath}")

    elif filepath.stat().st_size == 0:
        logging.info(f"file already exists but is empty: {filepath}")

    else:
        logging.info(f"file already exists: {filepath}")

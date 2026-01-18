from __future__ import annotations

from pathlib import Path


CONTACTS_FILENAME = "contacts.csv"


def data_dir() -> Path:
    """
    Where CSV files live.
    For now: project root (current working directory when you run).
    You can later switch to ~/.your_app_name/ without changing the rest of the code.
    """
    return Path.cwd()


def contacts_csv_path() -> Path:
    return data_dir() / CONTACTS_FILENAME


def desktop_dir() -> Path:
    home = Path.home()
    d = home / "Desktop"
    return d if d.exists() and d.is_dir() else home

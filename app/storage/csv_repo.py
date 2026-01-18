from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List, Sequence


class CsvRepo:
    """
    Generic CSV repository: handles headers, reading, appending, and writing full tables.
    """

    def __init__(self, path: Path, columns: Sequence[str]) -> None:
        self.path = path
        self.columns = list(columns)

    def ensure_exists(self) -> None:
        if not self.path.exists():
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self.columns)
                writer.writeheader()

    def read_all(self) -> List[Dict[str, str]]:
        if not self.path.exists():
            return []
        with self.path.open("r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                return []
            # Normalize: keep only known columns; missing -> ""
            rows: List[Dict[str, str]] = []
            for r in reader:
                rows.append({c: (r.get(c, "") or "") for c in self.columns})
            return rows

    def append(self, row: Dict[str, str]) -> None:
        self.ensure_exists()
        with self.path.open("a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.columns)
            writer.writerow({c: row.get(c, "") for c in self.columns})

    def write_all(self, rows: List[Dict[str, str]]) -> None:
        self.ensure_exists()
        with self.path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.columns)
            writer.writeheader()
            for r in rows:
                writer.writerow({c: r.get(c, "") for c in self.columns})

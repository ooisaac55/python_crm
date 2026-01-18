from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Sequence


class ExportService:
    def __init__(self, columns: Sequence[str]) -> None:
        self.columns = list(columns)

    def export_csv(self, *, rows: List[Dict[str, str]], out_dir: Path, prefix: str) -> Path:
        out_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = out_dir / f"{prefix}_{ts}.csv"

        with out_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.columns)
            writer.writeheader()
            for r in rows:
                writer.writerow({c: r.get(c, "") for c in self.columns})

        return out_path

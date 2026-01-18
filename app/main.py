from __future__ import annotations

from app.cli import CliApp, ConsoleUI
from app.services.contact_service import ContactService
from app.services.export_service import ExportService
from app.storage.csv_repo import CsvRepo
from app.storage.paths import contacts_csv_path


def main() -> None:
    repo = CsvRepo(path=contacts_csv_path(), columns=ContactService.COLUMNS)
    contact_service = ContactService(repo=repo)
    export_service = ExportService(columns=ContactService.COLUMNS)

    ui = ConsoleUI()  # Swap this with your own UI class later
    app = CliApp(ui=ui, contacts=contact_service, exporter=export_service)
    app.run()


if __name__ == "__main__":
    main()

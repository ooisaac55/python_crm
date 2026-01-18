from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence

from app.models.contact import Contact
from app.services.contact_service import ContactService
from app.services.export_service import ExportService
from app.storage.paths import desktop_dir


# ---------------- UI abstraction (plug your UI in here) ----------------

class UI:
    def menu(self) -> str:
        raise NotImplementedError

    def prompt(self, label: str, required: bool = False) -> str:
        raise NotImplementedError

    def choose(self, label: str, choices: Sequence[str]) -> str:
        raise NotImplementedError

    def info(self, msg: str) -> None:
        raise NotImplementedError

    def table(self, rows: List[Dict[str, str]], columns: Sequence[str]) -> None:
        raise NotImplementedError


class ConsoleUI(UI):
    def menu(self) -> str:
        print("\n==============================")
        print(" Company Contacts - Main Menu ")
        print("==============================")
        print("1) Add contact")
        print("2) Read contacts")
        print("3) Find/search + export")
        print("4) Quit")
        return self.choose("Select an option (1-4): ", ["1", "2", "3", "4"])

    def prompt(self, label: str, required: bool = False) -> str:
        while True:
            v = (input(label) or "").strip()
            if v or not required:
                return v
            print("  -> Required. Please enter a value.")

    def choose(self, label: str, choices: Sequence[str]) -> str:
        s = {c.lower(): c.lower() for c in choices}
        while True:
            v = (input(label) or "").strip().lower()
            if v in s:
                return v
            print(f"  -> Invalid. Choose one of: {', '.join(choices)}")

    def info(self, msg: str) -> None:
        print(msg)

    def table(self, rows: List[Dict[str, str]], columns: Sequence[str]) -> None:
        if not rows:
            print("(no results)")
            return

        cols = list(columns)
        max_width = 36

        def clip(x: str) -> str:
            x = (x or "").replace("\n", " ").replace("\r", " ")
            return x if len(x) <= max_width else x[: max_width - 1] + "…"

        widths = {c: len(c) for c in cols}
        for r in rows:
            for c in cols:
                widths[c] = max(widths[c], len(clip(r.get(c, ""))))

        header = " | ".join(c.ljust(widths[c]) for c in cols)
        sep = "-+-".join("-" * widths[c] for c in cols)
        print(header)
        print(sep)
        for r in rows:
            line = " | ".join(clip(r.get(c, "")).ljust(widths[c]) for c in cols)
            print(line)


# ---------------- CLI controller ----------------

@dataclass
class CliApp:
    ui: UI
    contacts: ContactService
    exporter: ExportService

    def run(self) -> None:
        while True:
            choice = self.ui.menu()

            if choice == "1":
                self._add_contact()
            elif choice == "2":
                self._read_contacts()
            elif choice == "3":
                self._find_and_export()
            elif choice == "4":
                self.ui.info("Goodbye!")
                return
            #else:
             #   print('Opss! Your input is not designed...')
             #   break

    def _add_contact(self) -> None:
        self.ui.info("\nAdd Contact\n-----------")

        ok, ctype = self.contacts.validate_type(self.ui.prompt("Type (b2b/c2c): ", required=True))
        if not ok:
            self.ui.info(f"  -> {ctype}")
            return

        company_name = self.ui.prompt("Company name: ", required=True)
        contact_name = self.ui.prompt("Contact name: ", required=True)
        poc = self.ui.prompt("POC (optional): ")
        email = self.ui.prompt("Email (optional): ")
        address = self.ui.prompt("Address (optional): ")
        status = self.ui.prompt("Status (e.g., Active/Prospect/Closed/Blacklisted): ", required=True)
        payment_comment = self.ui.prompt("Payment comment (optional): ")

        ok, last_order_date = self.contacts.validate_date_optional(
            self.ui.prompt("Last order date (YYYY-MM-DD, optional): ")
        )
        if not ok:
            self.ui.info(f"  -> {last_order_date}")
            return

        ok, delivery_date = self.contacts.validate_date_optional(
            self.ui.prompt("Delivery date (YYYY-MM-DD, optional): ")
        )
        if not ok:
            self.ui.info(f"  -> {delivery_date}")
            return

        contact = Contact.new(
            type=ctype,
            company_name=company_name,
            contact_name=contact_name,
            poc=poc,
            email=email,
            address=address,
            status=status,
            payment_comment=payment_comment,
            last_order_date=last_order_date,
            delivery_date=delivery_date,
        )

        saved = self.contacts.add_contact(contact)
        self.ui.info("\n✅ Saved contact:")
        self.ui.table([saved.to_row()], self.contacts.COLUMNS)

    def _read_contacts(self) -> None:
        self.ui.info("\nRead Contacts\n-------------")
        rows = self.contacts.list_contacts()
        if not rows:
            self.ui.info("No contacts yet.")
            return
        self.ui.table(rows, self.contacts.COLUMNS)
        self.ui.info(f"\nTotal contacts: {len(rows)}")

    def _find_and_export(self) -> None:
        self.ui.info("\nFind/Search Contacts\n--------------------")
        rows = self.contacts.list_contacts()
        if not rows:
            self.ui.info("No contacts yet.")
            return

        self.ui.info("Search modes:")
        self.ui.info("  1) Search by column")
        self.ui.info("  2) Global search (search across all columns)")
        mode = self.ui.choose("Choose 1 or 2: ", ["1", "2"])

        matches: List[Dict[str, str]]
        if mode == "1":
            cols = list(self.contacts.COLUMNS)
            self.ui.info("\nColumns:")
            for i, col in enumerate(cols, start=1):
                self.ui.info(f"  {i}) {col}")

            idx_str = self.ui.prompt("Select a column number: ", required=True)
            if not idx_str.isdigit() or not (1 <= int(idx_str) <= len(cols)):
                self.ui.info("  -> Invalid column number.")
                return

            column = cols[int(idx_str) - 1]
            query = self.ui.prompt(f"Enter value to search in '{column}': ", required=True)
            matches = self.contacts.search(rows, query=query, column=column)
        else:
            query = self.ui.prompt("Enter value to search (global): ", required=True)
            matches = self.contacts.search(rows, query=query, column=None)

        self.ui.info(f"\nFound {len(matches)} match(es).")
        if not matches:
            return

        self.ui.table(matches, self.contacts.COLUMNS)

        export_choice = self.ui.choose("\nExport these results to Desktop as CSV? (y/n): ", ["y", "n"])
        if export_choice == "y":
            out_path = self.exporter.export_csv(
                rows=matches,
                out_dir=desktop_dir(),
                prefix="contact_search_results",
            )
            self.ui.info(f"✅ Exported to: {out_path}")
        else:
            self.ui.info("Export skipped.")

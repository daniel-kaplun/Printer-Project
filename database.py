
import csv
from pathlib import Path


class PrinterDatabase:
    def __init__(self) -> None:
        """Initialize the printer database file path."""
        self.file_path = Path(__file__).parent / "printer_database.csv"

    def load_printers(self) -> list[dict[str, str]]:
        """Load printer records from the CSV file."""
        with open(self.file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            printers = list(reader)

        return printers

    def create_printer_dictionary(self) -> dict[str, dict[str, str]]:
        """Organize printer records into a dictionary using printer IDs."""
        printer_dict = {}
        printers = self.load_printers()

        for printer in printers:
            printer_id = printer["printer_id"]
            printer_info = {}

            for key, value in printer.items():
                if key != "printer_id":
                    printer_info[key] = value

            printer_dict[printer_id] = printer_info

        return printer_dict

    def save_purchase_request(
        self,
        ticket: str,
        printer_id: str,
        printer: str,
        reason: str,
        price: str,
        location: str
    ) -> None:
        """Save a purchase request to the orders CSV file."""
        file_path = Path(__file__).parent / "printer_orders.csv"

        with open(file_path, "a", newline="", encoding="utf-8") as file:
            fieldnames = ["ticket", "printer_id", "printer", "reason", "price", "location"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if file.tell() == 0:
                writer.writeheader()

            writer.writerow({
                "ticket": ticket,
                "printer_id": printer_id,
                "printer": printer,
                "reason": reason,
                "price": price,
                "location": location
            })

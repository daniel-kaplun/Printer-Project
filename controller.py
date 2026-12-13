import csv
from PyQt6.QtGui import QPixmap
from pathlib import Path
from PyQt6.QtWidgets import QMessageBox

from gui import PrinterPurchaseGUI
from database import PrinterDatabase


class Controller:
    def __init__(self, gui: PrinterPurchaseGUI, database: PrinterDatabase) -> None:
        """Initialize the controller and connect GUI signals."""
        self.gui = gui
        self.database = database

        self.printers = self.database.create_printer_dictionary()

        for printer_id, printer in self.printers.items():
            self.gui.printer_dropdown.addItem(
                printer["name"],
                printer_id
            )

        self.gui.printer_dropdown.currentIndexChanged.connect(
            self.printer_selected
        )

        self.printer_selected(
            self.gui.printer_dropdown.currentIndex()
        )

        self.gui.submit_button.clicked.connect(self.submit_request)
        self.gui.clear_button.clicked.connect(self.clear_form)

    def printer_selected(self, index: int) -> None:
        """Display information and the image of the selected printer."""
        printer_id = self.gui.printer_dropdown.currentData()

        if printer_id is None:
            return

        printer = self.printers[printer_id]
        self.gui.printer_title.setText(printer["name"])
        self.gui.printer_description.setText(printer["description"])
        self.gui.printer_price.setText("$" + printer["price"])

        image_path = Path(__file__).parent / "Images" / printer["image_filename"]
        pixmap = QPixmap(str(image_path))

        if pixmap.isNull():
            print("Could not load image:", image_path)

        self.gui.printer_image.setPixmap(pixmap)

    def submit_request(self) -> None:
        """Validate and save the user's printer purchase request."""
        ticket = self.gui.ticket_number_input.text().strip()
        printer = self.gui.printer_title.text().strip()
        reason = self.gui.reason_for_purchase_input.text().strip()
        price = self.gui.printer_price.text().strip()
        location = self.gui.location_input.text().strip()

        printer_id = self.gui.printer_dropdown.currentData()

        if not ticket or not reason or not location:
            QMessageBox.warning(
                self.gui,
                "Missing Information",
                "Please fill in all required fields."
            )
            return

        if printer_id is None:
            QMessageBox.warning(
                self.gui,
                "Missing Information",
                "Please select a printer."
            )
            return

        try:
            self.database.save_purchase_request(
                ticket,
                printer_id,
                printer,
                reason,
                price,
                location
            )

        except (OSError, csv.Error) as error:
            QMessageBox.critical(
                self.gui,
                "Save Error",
                f"Could not save the purchase request:\n{error}"
            )
            return

        QMessageBox.information(
            self.gui,
            "Success",
            "Purchase request submitted successfully!"
        )

        self.clear_form()

    def clear_form(self) -> None:
        """Clear the input fields and reset the printer selection."""
        self.gui.ticket_number_input.clear()
        self.gui.reason_for_purchase_input.clear()
        self.gui.location_input.clear()

        self.gui.printer_dropdown.setCurrentIndex(0)
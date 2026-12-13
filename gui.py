from pathlib import Path
from PyQt6.QtWidgets import QDialog
from PyQt6 import uic


class PrinterPurchaseGUI(QDialog):
    def __init__(self) -> None:
        """Initialize the printer purchase GUI."""
        super().__init__()

        ui_file = Path(__file__).parent / "Printer_Purchase.ui"
        uic.loadUi(str(ui_file), self)
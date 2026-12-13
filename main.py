import sys
from PyQt6.QtWidgets import QApplication

from gui import PrinterPurchaseGUI
from database import PrinterDatabase
from controller import Controller


app = QApplication(sys.argv)


window = PrinterPurchaseGUI()
database = PrinterDatabase()
controller = Controller(window, database)

window.show()

sys.exit(app.exec())

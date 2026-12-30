
import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from crosshair_overlay import CrosshairOverlay

app = QApplication(sys.argv)

overlay = CrosshairOverlay()

overlay.color = QColor("#00ff00")
overlay.size_cross = 15
overlay.thickness = 3

overlay.setWindowFlags(
    Qt.WindowType.FramelessWindowHint
    | Qt.WindowType.WindowStaysOnTopHint
    | Qt.WindowType.Tool
)

overlay.setAttribute(
    Qt.WidgetAttribute.WA_TranslucentBackground
)

overlay.setAttribute(
    Qt.WidgetAttribute.WA_TransparentForMouseEvents
)

overlay.showFullScreen()

sys.exit(app.exec())

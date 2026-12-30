```python
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QPen, QColor


class CrosshairOverlay(QWidget):

    def __init__(self):
        super().__init__()

        self.size_cross = 12
        self.thickness = 2
        self.color = QColor(0, 255, 0)

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )

        self.showFullScreen()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setPen(QPen(self.color, self.thickness))

        x = self.width() // 2
        y = self.height() // 2
        s = self.size_cross

        painter.drawLine(x - s, y, x + s, y)
        painter.drawLine(x, y - s, x, y + s)

        painter.end()

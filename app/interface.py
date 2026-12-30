
import sys

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QPushButton, QListWidget, QVBoxLayout,
    QHBoxLayout, QFrame, QSlider, QComboBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QPen, QColor


class CrosshairPreview(QWidget):
    def __init__(self):
        super().__init__()
        self.size_cross = 15
        self.thickness = 3
        self.color = QColor("#39ff72")
        self.setMinimumHeight(180)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(self.color, self.thickness))

        x = self.width() // 2
        y = self.height() // 2
        s = self.size_cross

        painter.drawLine(x - s, y, x + s, y)
        painter.drawLine(x, y - s, x, y + s)
        painter.end()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Adaptive Crosshair AI")
        self.resize(1000, 650)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #101713;
                color: white;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QFrame {
                background-color: #1b2921;
                border: 1px solid #294333;
                border-radius: 12px;
            }

            QPushButton {
                background-color: #245c38;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px;
            }

            QPushButton:hover {
                background-color: #39ff72;
                color: black;
            }

            QListWidget, QComboBox {
                background-color: #1b2921;
                border: 1px solid #294333;
                border-radius: 8px;
                padding: 8px;
            }

            QSlider::groove:horizontal {
                background: #294333;
                height: 6px;
            }

            QSlider::handle:horizontal {
                background: #39ff72;
                width: 15px;
                margin: -5px 0;
                border-radius: 7px;
            }
        """)

        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)

        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        side = QVBoxLayout(sidebar)

        logo = QLabel("🎯 ADAPTIVE AI")
        logo.setStyleSheet(
            "color: #39ff72; font-size: 21px; font-weight: bold;"
        )
        side.addWidget(logo)

        for name in [
            "🏠 Accueil",
            "🎯 Bibliothèque",
            "🎮 Mes jeux",
            "🎨 Personnalisation",
            "📊 Entraînement"
        ]:
            button = QPushButton(name)
            side.addWidget(button)

        side.addStretch()
        side.addWidget(QLabel("VERSION 1.0"))
        layout.addWidget(sidebar)

        content = QVBoxLayout()

        title = QLabel("CONTROL PANEL")
        title.setStyleSheet(
            "font-size: 28px; color: #39ff72; font-weight: bold;"
        )
        content.addWidget(title)

        subtitle = QLabel("Personnalise ton viseur gaming")
        subtitle.setStyleSheet("color: #9ab5a2;")
        content.addWidget(subtitle)

        preview_card = QFrame()
        preview_layout = QVBoxLayout(preview_card)

        preview_layout.addWidget(QLabel("APERÇU DU VISEUR"))

        self.preview = CrosshairPreview()
        preview_layout.addWidget(self.preview)

        content.addWidget(preview_card)

        settings = QFrame()
        settings_layout = QVBoxLayout(settings)

        settings_layout.addWidget(QLabel("CHOISIR UN VISEUR"))

        self.crosshairs = QListWidget()
        self.crosshairs.addItems([
            "Croix classique",
            "Petit point",
            "Cercle",
            "Croix fine",
            "Croix large",
            "Viseur esport"
        ])
        self.crosshairs.currentRowChanged.connect(
            self.select_crosshair
        )
        self.crosshairs.setCurrentRow(0)
        settings_layout.addWidget(self.crosshairs)

        settings_layout.addWidget(QLabel("COULEUR"))

        self.colors = QComboBox()
        self.colors.addItems([
            "Vert fluo",
            "Rouge",
            "Bleu",
            "Blanc",
            "Jaune"
        ])
        self.colors.currentIndexChanged.connect(
            self.change_color
        )
        settings_layout.addWidget(self.colors)

        settings_layout.addWidget(QLabel("TAILLE"))

        self.size_slider = QSlider(Qt.Orientation.Horizontal)
        self.size_slider.setRange(3, 35)
        self.size_slider.setValue(15)
        self.size_slider.valueChanged.connect(
            self.change_size
        )
        settings_layout.addWidget(self.size_slider)

        settings_layout.addWidget(QLabel("ÉPAISSEUR"))

        self.thickness_slider = QSlider(Qt.Orientation.Horizontal)
        self.thickness_slider.setRange(1, 8)
        self.thickness_slider.setValue(3)
        self.thickness_slider.valueChanged.connect(
            self.change_thickness
        )
        settings_layout.addWidget(self.thickness_slider)

        content.addWidget(settings)

        self.apply_button = QPushButton("APPLIQUER LE VISEUR")
        content.addWidget(self.apply_button)

        layout.addLayout(content)

    def select_crosshair(self, index):
        self.preview.update()

    def change_color(self, index):
        colors = [
            "#39ff72",
            "#ff3333",
            "#3399ff",
            "#ffffff",
            "#ffff00"
        ]
        self.preview.color = QColor(colors[index])
        self.preview.update()

    def change_size(self, value):
        self.preview.size_cross = value
        self.preview.update()

    def change_thickness(self, value):
        self.preview.thickness = value
        self.preview.update()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

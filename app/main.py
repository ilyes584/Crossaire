```python
import sys

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from PySide6.QtGui import QColor

from game_detector import detect_game
from crosshair_overlay import CrosshairOverlay
from profiles import PROFILES


app = QApplication(sys.argv)

overlay = CrosshairOverlay()
overlay.hide()

current_game = None


def check_game():
    global current_game

    game = detect_game()

    if game is None:
        overlay.hide()
        current_game = None
        return

    if game != current_game:
        profile = PROFILES.get(game)

        if profile:
            overlay.color = QColor(profile["color"])
            overlay.size_cross = profile["size"]
            overlay.thickness = profile["thickness"]
            overlay.update()

            current_game = game
            overlay.showFullScreen()


timer = QTimer()
timer.timeout.connect(check_game)
timer.start(1000)

sys.exit(app.exec())
```

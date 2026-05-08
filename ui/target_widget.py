from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QColor, QPen, QBrush
from PyQt5.QtCore import Qt


class TargetWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.hit_points = []

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        center_x = self.width() // 2
        center_y = self.height() // 2

        radius_list = [220, 180, 140, 100, 60]

        colors = [
            "#FFFFFF",
            "#000000",
            "#2196F3",
            "#F44336",
            "#FFEB3B"
        ]

        # Draw target circles
        for radius, color in zip(radius_list, colors):
            painter.setBrush(QBrush(QColor(color)))
            painter.setPen(QPen(Qt.black, 2))

            painter.drawEllipse(
                center_x - radius // 2,
                center_y - radius // 2,
                radius,
                radius
            )

        # Draw hit markers
        painter.setBrush(QBrush(QColor("#00FF00")))

        for point in self.hit_points:
            painter.drawEllipse(point[0], point[1], 12, 12)

    def add_hit(self, x, y):
        self.hit_points.append((x, y))

        self.update()
from PyQt5.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QHBoxLayout
)

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from datetime import datetime


class TopBar(QWidget):
    def __init__(self, parent=None, title="PAGE"):
        super().__init__()

        self.parent = parent
        self.title = title

        self.setup_ui()

        # Live clock timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        self.update_clock()

    def setup_ui(self):
        layout = QHBoxLayout()

        layout.setContentsMargins(10, 10, 10, 10)

        # ================= BACK BUTTON =================
        back_button = QPushButton("← BACK")

        back_button.clicked.connect(self.parent.show_dashboard)

        back_button.setStyleSheet("""
            QPushButton {
                background-color: #1E1E1E;
                color: white;
                border: 2px solid #00C853;
                border-radius: 8px;
                padding: 10px 20px;
            }

            QPushButton:hover {
                background-color: #00C853;
                color: black;
            }
        """)

        # ================= TITLE =================
        title_label = QLabel(self.title)

        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)

        title_label.setFont(title_font)

        title_label.setStyleSheet("""
            color: white;
        """)

        title_label.setAlignment(Qt.AlignCenter)

        # ================= STATUS =================
        status_label = QLabel("SYSTEM ONLINE")

        status_label.setStyleSheet("""
            color: #00C853;
            font-size: 14px;
            font-weight: bold;
        """)

        # ================= CLOCK =================
        self.clock_label = QLabel()

        self.clock_label.setStyleSheet("""
            color: white;
            font-size: 14px;
        """)

        # Layout
        layout.addWidget(back_button)
        layout.addStretch()
        layout.addWidget(title_label)
        layout.addStretch()
        layout.addWidget(status_label)
        layout.addSpacing(20)
        layout.addWidget(self.clock_label)

        self.setLayout(layout)

    def update_clock(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.clock_label.setText(current_time)
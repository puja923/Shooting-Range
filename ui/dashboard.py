from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class Dashboard(QWidget):
    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(40, 40, 40, 40)
        main_layout.setSpacing(30)

        # Title
        title = QLabel("SHOOTING RANGE SYSTEM")
        title.setAlignment(Qt.AlignCenter)

        title_font = QFont()
        title_font.setPointSize(26)
        title_font.setBold(True)

        title.setFont(title_font)

        title.setStyleSheet("""
            color: white;
            letter-spacing: 2px;
        """)

        main_layout.addWidget(title)

        # Buttons
        button_layout = QVBoxLayout()
        button_layout.setSpacing(20)

        # START SHOOTING
        start_button = self.create_button("START SHOOTING")
        start_button.clicked.connect(self.parent.show_shooting_page)

        # SETTINGS
        settings_button = self.create_button("SETTINGS")
        settings_button.clicked.connect(self.parent.show_settings_page)

        # DIAGNOSTICS
        diagnostics_button = self.create_button("DIAGNOSTICS")
        diagnostics_button.clicked.connect(self.parent.show_diagnostics_page)

        # HISTORY
        history_button = self.create_button("SESSION HISTORY")
        history_button.clicked.connect(self.parent.show_history_page)

        # SHUTDOWN
        shutdown_button = self.create_button("SHUTDOWN")

        buttons = [
            start_button,
            settings_button,
            diagnostics_button,
            history_button,
            shutdown_button
        ]

        for button in buttons:
            button_layout.addWidget(button)

        main_layout.addLayout(button_layout)

        # Status Bar
        status_frame = QFrame()

        status_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 8px;
            padding: 10px;
        """)

        status_layout = QHBoxLayout()

        status_label = QLabel("SYSTEM STATUS : ONLINE")

        status_font = QFont()
        status_font.setPointSize(12)
        status_font.setBold(True)

        status_label.setFont(status_font)

        status_label.setStyleSheet("""
            color: #00C853;
        """)

        status_layout.addWidget(status_label)

        status_frame.setLayout(status_layout)

        main_layout.addWidget(status_frame)

        self.setLayout(main_layout)

    # Reusable Button
    def create_button(self, text):
        button = QPushButton(text)

        button.setMinimumHeight(70)

        button_font = QFont()
        button_font.setPointSize(16)
        button_font.setBold(True)

        button.setFont(button_font)

        button.setStyleSheet("""
            QPushButton {
                background-color: #1E1E1E;
                color: white;
                border: 2px solid #00C853;
                border-radius: 10px;
            }

            QPushButton:hover {
                background-color: #00C853;
                color: black;
            }

            QPushButton:pressed {
                background-color: #00A844;
            }
        """)

        return button
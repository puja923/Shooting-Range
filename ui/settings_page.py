from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFrame,
    QLineEdit,
    QComboBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ui.top_bar import TopBar


class SettingsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        # =====================================================
        # TOP BAR
        # =====================================================
        top_bar = TopBar(self.parent, "SETTINGS")

        main_layout.addWidget(top_bar)

        # =====================================================
        # SETTINGS PANEL
        # =====================================================
        settings_frame = QFrame()

        settings_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
        """)

        settings_layout = QVBoxLayout()

        settings_layout.setSpacing(25)

        # Session Time
        session_row = self.create_input_row(
            "SESSION TIME",
            QLineEdit("02:30")
        )

        # Difficulty
        difficulty_box = QComboBox()

        difficulty_box.addItems([
            "Easy",
            "Medium",
            "Hard"
        ])

        difficulty_row = self.create_input_row(
            "DIFFICULTY",
            difficulty_box
        )

        # Target Count
        target_row = self.create_input_row(
            "TARGET COUNT",
            QLineEdit("5")
        )

        # RS485 Port
        rs485_row = self.create_input_row(
            "RS485 PORT",
            QLineEdit("COM3")
        )

        # Save Button
        save_button = QPushButton("SAVE SETTINGS")

        save_button.setMinimumHeight(60)

        save_button.setStyleSheet("""
            QPushButton {
                background-color: #00C853;
                color: black;
                border-radius: 10px;
                font-size: 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #00E676;
            }
        """)

        # Add rows
        settings_layout.addLayout(session_row)
        settings_layout.addLayout(difficulty_row)
        settings_layout.addLayout(target_row)
        settings_layout.addLayout(rs485_row)

        settings_layout.addSpacing(30)

        settings_layout.addWidget(save_button)

        settings_frame.setLayout(settings_layout)

        main_layout.addWidget(settings_frame)

        self.setLayout(main_layout)

    # =====================================================
    # REUSABLE INPUT ROW
    # =====================================================
    def create_input_row(self, label_text, widget):
        row = QHBoxLayout()

        label = QLabel(label_text)

        label.setMinimumWidth(220)

        label.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
        """)

        widget.setMinimumHeight(45)

        widget.setStyleSheet("""
            background-color: #121212;
            color: white;
            border: 2px solid #00C853;
            border-radius: 8px;
            padding: 8px;
            font-size: 16px;
        """)

        row.addWidget(label)
        row.addWidget(widget)

        return row
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignCenter)

        # Title
        title = QLabel("SHOOTING RANGE SYSTEM")
        title.setAlignment(Qt.AlignCenter)

        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)

        title.setFont(title_font)

        title.setStyleSheet("""
            color: white;
            letter-spacing: 2px;
        """)

        # Loading text
        loading = QLabel("Initializing System...")
        loading.setAlignment(Qt.AlignCenter)

        loading_font = QFont()
        loading_font.setPointSize(14)

        loading.setFont(loading_font)

        loading.setStyleSheet("""
            color: #00C853;
            margin-top: 20px;
        """)

        # Add widgets
        layout.addWidget(title)
        layout.addWidget(loading)

        self.setLayout(layout)
from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFrame,
    QScrollArea,
    QTextEdit
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ui.top_bar import TopBar


class DiagnosticsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        self.setup_ui()

    def setup_ui(self):
        # Set dark background for the entire page
        self.setStyleSheet("background-color: #121212;")

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(10)

        # =====================================================
        # SCROLL AREA
        # =====================================================
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            border: none;
            background-color: #121212;
        """)

        scroll_widget = QWidget()
        scroll_widget.setStyleSheet("background-color: #121212;")
        
        content_layout = QVBoxLayout(scroll_widget)
        content_layout.setContentsMargins(15, 15, 15, 15)
        content_layout.setSpacing(15)

        # =====================================================
        # TOP BAR
        # =====================================================
        top_bar = TopBar(self.parent, "DIAGNOSTICS")
        content_layout.addWidget(top_bar)

        # =====================================================
        # STATUS PANEL
        # =====================================================
        status_frame = QFrame()
        status_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
        """)

        status_layout = QVBoxLayout()

        status_items = [
            ("SYSTEM STATUS", "ONLINE"),
            ("RS485 STATUS", "CONNECTED"),
            ("TARGET CONTROLLER", "ACTIVE"),
            ("SENSOR STATUS", "READY")
        ]

        for title, value in status_items:
            row = QHBoxLayout()

            label = QLabel(title)
            label.setStyleSheet("""
                color: white;
                font-size: 16px;
                font-weight: bold;
            """)

            value_label = QLabel(value)
            value_label.setStyleSheet("""
                color: #00C853;
                font-size: 16px;
                font-weight: bold;
            """)

            row.addWidget(label)
            row.addStretch()
            row.addWidget(value_label)

            status_layout.addLayout(row)

        status_frame.setLayout(status_layout)

        # =====================================================
        # CONNECTED TARGETS
        # =====================================================
        targets_frame = QFrame()
        targets_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
        """)

        targets_layout = QVBoxLayout()

        targets_title = QLabel("CONNECTED TARGETS")
        targets_title.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
        """)

        targets_layout.addWidget(targets_title)

        targets = [
            ("Target 1", "ONLINE"),
            ("Target 2", "ONLINE"),
            ("Target 3", "OFFLINE"),
            ("Target 4", "ONLINE")
        ]

        for target_name, status in targets:
            row = QHBoxLayout()

            name_label = QLabel(target_name)
            name_label.setStyleSheet("""
                color: white;
                font-size: 15px;
            """)

            status_label = QLabel(status)
            status_color = "#00C853" if status == "ONLINE" else "#F44336"
            status_label.setStyleSheet(f"""
                color: {status_color};
                font-size: 15px;
                font-weight: bold;
            """)

            row.addWidget(name_label)
            row.addStretch()
            row.addWidget(status_label)

            targets_layout.addLayout(row)

        targets_frame.setLayout(targets_layout)

        # =====================================================
        # SYSTEM LOGS
        # =====================================================
        logs_frame = QFrame()
        logs_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
        """)

        logs_layout = QVBoxLayout()

        logs_title = QLabel("LIVE SYSTEM LOGS")
        logs_title.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
        """)

        self.logs_box = QTextEdit()
        self.logs_box.setReadOnly(True)
        self.logs_box.setStyleSheet("""
            background-color: #121212;
            color: #00C853;
            border-radius: 8px;
            padding: 10px;
            font-size: 14px;
        """)

        self.logs_box.append("System Boot Successful")
        self.logs_box.append("RS485 Port Connected")
        self.logs_box.append("Target Controller Active")
        self.logs_box.append("Sensor Response OK")

        logs_layout.addWidget(logs_title)
        logs_layout.addWidget(self.logs_box)

        logs_frame.setLayout(logs_layout)

        # =====================================================
        # REFRESH BUTTON
        # =====================================================
        refresh_button = QPushButton("REFRESH STATUS")
        refresh_button.setMinimumHeight(60)
        refresh_button.setStyleSheet("""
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

        # =====================================================
        # ADD ALL WIDGETS
        # =====================================================
        content_layout.addWidget(status_frame)
        content_layout.addWidget(targets_frame)
        content_layout.addWidget(logs_frame)
        content_layout.addWidget(refresh_button)

        scroll.setWidget(scroll_widget)

        main_layout.addWidget(scroll)

        self.setLayout(main_layout)
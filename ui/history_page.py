from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHBoxLayout,
    QFrame
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ui.top_bar import TopBar


class HistoryPage(QWidget):
    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        # =====================================================
        # TOP BAR
        # =====================================================
        top_bar = TopBar(self.parent, "SESSION HISTORY")

        main_layout.addWidget(top_bar)

        # =====================================================
        # TITLE
        # =====================================================
        title = QLabel("SESSION HISTORY")

        title.setStyleSheet("""
            color: white;
            font-size: 24px;
            font-weight: bold;
            margin-top: 10px;
            margin-bottom: 10px;
        """)

        main_layout.addWidget(title)

        # =====================================================
        # TABLE FRAME
        # =====================================================
        table_frame = QFrame()

        table_frame.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
            padding: 15px;
        """)

        table_layout = QVBoxLayout()

        # =====================================================
        # TABLE
        # =====================================================
        self.history_table = QTableWidget()

        self.history_table.setColumnCount(5)

        self.history_table.setHorizontalHeaderLabels([
            "DATE",
            "SCORE",
            "ACCURACY",
            "DURATION",
            "STATUS"
        ])

        self.history_table.setRowCount(6)

        # Dummy Data
        data = [
            ["08-05-2026", "125", "85%", "02:30", "COMPLETED"],
            ["08-05-2026", "140", "91%", "03:00", "COMPLETED"],
            ["07-05-2026", "115", "78%", "02:10", "STOPPED"],
            ["07-05-2026", "160", "96%", "04:00", "COMPLETED"],
            ["06-05-2026", "102", "70%", "01:50", "FAILED"],
            ["06-05-2026", "132", "88%", "03:20", "COMPLETED"]
        ]

        for row_index, row_data in enumerate(data):
            for col_index, item in enumerate(row_data):
                table_item = QTableWidgetItem(item)

                table_item.setTextAlignment(Qt.AlignCenter)

                self.history_table.setItem(
                    row_index,
                    col_index,
                    table_item
                )

        # =====================================================
        # TABLE STYLE
        # =====================================================
        self.history_table.setStyleSheet("""
            QTableWidget {
                background-color: #121212;
                color: white;
                gridline-color: #2A2A2A;
                border: none;
                font-size: 14px;
            }

            QHeaderView::section {
                background-color: #00C853;
                color: black;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
                border: none;
            }
        """)

        self.history_table.verticalHeader().setVisible(False)

        self.history_table.setAlternatingRowColors(True)

        self.history_table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.history_table.horizontalHeader().setStretchLastSection(True)

        table_layout.addWidget(self.history_table)

        table_frame.setLayout(table_layout)

        main_layout.addWidget(table_frame)

        # =====================================================
        # BUTTONS
        # =====================================================
        button_layout = QHBoxLayout()

        export_button = QPushButton("EXPORT REPORT")

        delete_button = QPushButton("DELETE HISTORY")

        buttons = [export_button, delete_button]

        for button in buttons:
            button.setMinimumHeight(55)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #00C853;
                    color: black;
                    border-radius: 10px;
                    font-size: 16px;
                    font-weight: bold;
                }

                QPushButton:hover {
                    background-color: #00E676;
                }
            """)

            button_layout.addWidget(button)

        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)
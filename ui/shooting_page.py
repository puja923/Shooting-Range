import random

from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QFrame,
    QTextEdit
)

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

from ui.top_bar import TopBar
from ui.target_widget import TargetWidget


class ShootingPage(QWidget):
    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        # Fake values
        self.score = 0
        self.shots = 0
        self.accuracy = 100

        self.minutes = 2
        self.seconds = 30

        self.setup_ui()

        # Timer for fake updates
        self.simulation_timer = QTimer()
        self.simulation_timer.timeout.connect(self.fake_live_update)
        self.simulation_timer.start(2000)

        # Countdown timer
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self.update_timer)
        self.clock_timer.start(1000)

    def setup_ui(self):
        main_layout = QVBoxLayout()

        # ================= TOP BAR =================
        top_bar = TopBar(self.parent, "LIVE SHOOTING")

        main_layout.addWidget(top_bar)

        # ================= CENTER AREA =================
        center_layout = QHBoxLayout()

        # =====================================================
        # LEFT PANEL
        # =====================================================
        left_panel = QFrame()

        left_panel.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
        """)

        left_layout = QVBoxLayout()

        left_layout.setSpacing(20)

        # Score
        self.score_label = self.create_info_label("SCORE", "0")

        # Timer
        self.timer_label = self.create_info_label("TIMER", "02:30")

        # Shots
        self.shots_label = self.create_info_label("SHOTS", "0")

        # Accuracy
        self.accuracy_label = self.create_info_label("ACCURACY", "100%")

        left_layout.addWidget(self.score_label)
        left_layout.addWidget(self.timer_label)
        left_layout.addWidget(self.shots_label)
        left_layout.addWidget(self.accuracy_label)

        left_layout.addStretch()

        left_panel.setLayout(left_layout)

        # =====================================================
        # TARGET AREA
        # =====================================================
        self.target_widget = TargetWidget()

        self.target_widget.setStyleSheet("""
            background-color: #2A2A2A;
            border-radius: 10px;
        """)

        # =====================================================
        # RIGHT PANEL
        # =====================================================
        right_panel = QFrame()

        right_panel.setStyleSheet("""
            background-color: #1E1E1E;
            border-radius: 10px;
        """)

        right_layout = QVBoxLayout()

        log_title = QLabel("LIVE EVENT LOG")

        log_title.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
        """)

        self.event_log = QTextEdit()

        self.event_log.setReadOnly(True)

        self.event_log.setStyleSheet("""
            background-color: #121212;
            color: #00C853;
            border-radius: 8px;
            padding: 10px;
            font-size: 14px;
        """)

        right_layout.addWidget(log_title)
        right_layout.addWidget(self.event_log)

        right_panel.setLayout(right_layout)

        # =====================================================
        # ADD PANELS
        # =====================================================
        center_layout.addWidget(left_panel, 1)
        center_layout.addWidget(self.target_widget, 3)
        center_layout.addWidget(right_panel, 1)

        main_layout.addLayout(center_layout)

        # =====================================================
        # BOTTOM BUTTONS
        # =====================================================
        control_layout = QHBoxLayout()

        # =====================================================
        # CONTROL BUTTONS
        # =====================================================

        self.start_button = QPushButton("START")
        self.pause_button = QPushButton("PAUSE")
        self.reset_button = QPushButton("RESET")
        self.end_button = QPushButton("END SESSION")

        buttons = [
            self.start_button,
            self.pause_button,
            self.reset_button,
            self.end_button
        ]

        for button in buttons:
            button.setMinimumHeight(60)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #1E1E1E;
                    color: white;
                    border: 2px solid #00C853;
                    border-radius: 8px;
                    font-size: 16px;
                    font-weight: bold;
                }

                QPushButton:hover {
                    background-color: #00C853;
                    color: black;
                }
            """)

            control_layout.addWidget(button)

        main_layout.addLayout(control_layout)

        # =====================================================
        # BUTTON EVENTS
        # =====================================================

        self.start_button.clicked.connect(self.start_session)
        self.pause_button.clicked.connect(self.pause_session)
        self.reset_button.clicked.connect(self.reset_session)
        self.end_button.clicked.connect(self.end_session)

        self.setLayout(main_layout)

    # =====================================================
    # CREATE INFO BOX
    # =====================================================
    def create_info_label(self, title, value):
        label = QLabel(f"{title}\n\n{value}")

        label.setAlignment(Qt.AlignCenter)

        label.setMinimumHeight(120)

        label.setStyleSheet("""
            background-color: #121212;
            color: white;
            border-radius: 10px;
            font-size: 20px;
            font-weight: bold;
        """)

        return label

    # =====================================================
    # FAKE LIVE DATA
    # =====================================================
    def fake_live_update(self):
        self.score += random.randint(5, 15)

        self.shots += 1

        self.accuracy = random.randint(70, 100)

        # Update labels
        self.score_label.setText(f"SCORE\n\n{self.score}")

        self.shots_label.setText(f"SHOTS\n\n{self.shots}")

        self.accuracy_label.setText(
            f"ACCURACY\n\n{self.accuracy}%"
        )

        # Add log
        target_id = random.randint(1, 5)

        self.event_log.append(
            f"Target {target_id} Hit"
        )

        # Add hit marker
        x = random.randint(200, 500)
        y = random.randint(150, 400)

        self.target_widget.add_hit(x, y)

    # =====================================================
    # TIMER
    # =====================================================
    def update_timer(self):
        if self.seconds == 0:
            if self.minutes == 0:
                return

            self.minutes -= 1
            self.seconds = 59

        else:
            self.seconds -= 1

        time_text = f"{self.minutes:02}:{self.seconds:02}"

        self.timer_label.setText(f"TIMER\n\n{time_text}")

    # =====================================================
    # START SESSION
    # =====================================================
    def start_session(self):
        self.simulation_timer.start(2000)
        self.clock_timer.start(1000)

        self.event_log.append("SESSION STARTED")

    # =====================================================
    # PAUSE SESSION
    # =====================================================
    def pause_session(self):
        self.simulation_timer.stop()
        self.clock_timer.stop()

        self.event_log.append("SESSION PAUSED")

    # =====================================================
    # RESET SESSION
    # =====================================================
    def reset_session(self):
        self.score = 0
        self.shots = 0
        self.accuracy = 100

        self.minutes = 2
        self.seconds = 30

        # Reset labels
        self.score_label.setText("SCORE\n\n0")

        self.shots_label.setText("SHOTS\n\n0")

        self.accuracy_label.setText("ACCURACY\n\n100%")

        self.timer_label.setText("TIMER\n\n02:30")

        # Clear logs
        self.event_log.clear()

        # Clear target hits
        self.target_widget.hit_points.clear()

        self.target_widget.update()

        self.event_log.append("SESSION RESET")

    # =====================================================
    # END SESSION
    # =====================================================
    def end_session(self):
        self.simulation_timer.stop()
        self.clock_timer.stop()

        self.event_log.append("SESSION ENDED")
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtCore import QTimer

from ui.splash_screen import SplashScreen
from ui.dashboard import Dashboard
from ui.shooting_page import ShootingPage
from ui.settings_page import SettingsPage
from ui.diagnostics_page import DiagnosticsPage
from ui.history_page import HistoryPage


class BaseWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Shooting Range System")

        self.resize(1200, 800)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #121212;
            }
        """)

        self.show_splash_screen()

    # Splash Screen
    def show_splash_screen(self):
        splash = SplashScreen()
        self.setCentralWidget(splash)

        QTimer.singleShot(3000, self.show_dashboard)

    # Dashboard
    def show_dashboard(self):
        dashboard = Dashboard(self)
        self.setCentralWidget(dashboard)

    # Shooting Page
    def show_shooting_page(self):
        page = ShootingPage(self)
        self.setCentralWidget(page)

    # Settings Page
    def show_settings_page(self):
        page = SettingsPage(self)
        self.setCentralWidget(page)

    # Diagnostics Page
    def show_diagnostics_page(self):
        page = DiagnosticsPage(self)
        self.setCentralWidget(page)

    # History Page
    def show_history_page(self):
        page = HistoryPage(self)
        self.setCentralWidget(page)
import sys
from PyQt5.QtWidgets import QApplication
from ui.base_window import BaseWindow


def main():
    app = QApplication(sys.argv)

    window = BaseWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
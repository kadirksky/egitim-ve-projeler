import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QComboBox,
    QLabel,
)


class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(50, 50, 400, 400)
        self.setWindowTitle("PyQt5 Dersi")

        combo = QComboBox(self)
        combo.addItem("Ford")
        combo.addItem("Tesla")
        combo.addItem("BYD")
        combo.move(100, 100)

        self.label = QLabel(self)
        self.label.move(50, 20)

        combo.activated[str].connect(self.degistirme)

        self.show()

    def degistirme(self, yazi):
        self.label.setText(yazi)
        self.label.adjustSize()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
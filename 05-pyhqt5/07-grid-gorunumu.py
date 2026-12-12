import sys
from PyQt5.QtWidgets import (
    QApplication,
    QDialog,
    QGridLayout,
    QPushButton,
    QVBoxLayout,
)


class GridPencere(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ders 9 - Grid Görünümü")
        self.setGeometry(100, 100, 300, 300)

        self.grid_olustur()

    def grid_olustur(self):
        self.grid = QGridLayout()

        # (widget, satır, sütun)
        self.grid.addWidget(QPushButton("0"), 0, 0)
        self.grid.addWidget(QPushButton("9"), 0, 1)
        self.grid.addWidget(QPushButton("8"), 0, 2)

        self.grid.addWidget(QPushButton("7"), 1, 0)
        self.grid.addWidget(QPushButton("6"), 1, 1)
        self.grid.addWidget(QPushButton("5"), 1, 2)

        self.grid.addWidget(QPushButton("4"), 2, 0)
        self.grid.addWidget(QPushButton("3"), 2, 1)
        self.grid.addWidget(QPushButton("2"), 2, 2)

        self.grid.addWidget(QPushButton("1"), 3, 1)

        
        self.grid.setRowStretch(1, 2)
        self.grid.setColumnStretch(1, 5)

        ana_layout = QVBoxLayout()
        ana_layout.addLayout(self.grid)
        self.setLayout(ana_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = GridPencere()
    pencere.show()
    sys.exit(app.exec_())
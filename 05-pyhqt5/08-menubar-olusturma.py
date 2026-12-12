import sys
from PyQt5.QtWidgets import (
    QApplication,
    QDialog,
    QGridLayout,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
)


class Pencere(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ders 10 - Yatay Düzen (QHBoxLayout)")
        self.setGeometry(100, 100, 400, 350)

        self.ana_layout = QVBoxLayout()

        self.grid_olustur()
        self.yatay_duzen_olustur()

        self.setLayout(self.ana_layout)

    def grid_olustur(self):
        grid = QGridLayout()
        grid.addWidget(QPushButton("1"), 0, 0)
        grid.addWidget(QPushButton("2"), 0, 1)
        grid.addWidget(QPushButton("3"), 1, 0)
        grid.addWidget(QPushButton("4"), 1, 1)
        self.ana_layout.addLayout(grid)

    def yatay_duzen_olustur(self):
        yatay = QHBoxLayout()

        buton_mavi = QPushButton("Mavi")
        buton_kirmizi = QPushButton("Kırmızı")
        buton_sari = QPushButton("Sarı")

        buton_mavi.clicked.connect(self.tikla_mavi)
        buton_kirmizi.clicked.connect(self.tikla_kirmizi)
        buton_sari.clicked.connect(self.tikla_sari)

        yatay.addWidget(buton_mavi)
        yatay.addWidget(buton_kirmizi)
        yatay.addWidget(buton_sari)

        self.ana_layout.addLayout(yatay)

    def tikla_mavi(self):
        print("Mavi")

    def tikla_kirmizi(self):
        print("Kırmızı")

    def tikla_sari(self):
        print("Sarı")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(app.exec_())
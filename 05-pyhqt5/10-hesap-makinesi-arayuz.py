import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QDialog,
    QGridLayout,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
)


class HesapMakinesiArayuz(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hesap Makinesi")
        self.resize(470, 380)

        ana_layout = QVBoxLayout()

        self.line_sonuc = QLineEdit()
        self.line_sonuc.setAlignment(Qt.AlignRight)
        self.line_sonuc.setFont(QFont("Arial", 20))
        self.line_sonuc.setMinimumHeight(45)
        ana_layout.addWidget(self.line_sonuc)

        grid = QGridLayout()
        buton_font = QFont("Arial", 14)

        tuslar = [
            ("(", 0, 0), ("%", 0, 1), ("/", 0, 2), ("*", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("-", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("+", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("=", 3, 3),
            ("C", 4, 0), ("0", 4, 1), ("00", 4, 2), (")", 4, 3),
        ]

        self.butonlar = {}
        for metin, satir, sutun in tuslar:
            btn = QPushButton(metin)
            btn.setFont(buton_font)
            btn.setMinimumSize(60, 50)
            grid.addWidget(btn, satir, sutun)
            self.butonlar[metin] = btn

        ana_layout.addLayout(grid)
        self.setLayout(ana_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = HesapMakinesiArayuz()
    pencere.show()
    sys.exit(app.exec_())
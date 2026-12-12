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


class HesapMakinesi(QDialog):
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

        tus_haritasi = [
            ("(", 0, 0), ("%", 0, 1), ("/", 0, 2), ("*", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("-", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("+", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("=", 3, 3),
            ("C", 4, 0), ("0", 4, 1), ("00", 4, 2), (")", 4, 3),
        ]

        self.butonlar = {}
        for etiket, satir, sutun in tus_haritasi:
            btn = QPushButton(etiket)
            btn.setFont(buton_font)
            btn.setMinimumSize(60, 50)
            grid.addWidget(btn, satir, sutun)
            self.butonlar[etiket] = btn

        ana_layout.addLayout(grid)
        self.setLayout(ana_layout)

        baglantilar = {
            "0": self.tus_0,
            "1": self.tus_1,
            "2": self.tus_2,
            "3": self.tus_3,
            "4": self.tus_4,
            "5": self.tus_5,
            "6": self.tus_6,
            "7": self.tus_7,
            "8": self.tus_8,
            "9": self.tus_9,
            "00": self.tus_00,
            "+": self.toplama,
            "-": self.cikarma,
            "*": self.carpma,
            "/": self.bolme,
            "(": self.parantez_ac,
            ")": self.parantez_kapat,
            "%": self.yuzde,
            "C": self.silme,
            "=": self.esitlik,
        }
        for etiket, fonksiyon in baglantilar.items():
            self.butonlar[etiket].clicked.connect(fonksiyon)

    def _ekle(self, karakter):
        icerik = self.line_sonuc.text()
        self.line_sonuc.setText(icerik + karakter)

    def tus_0(self):
        self._ekle("0")

    def tus_1(self):
        self._ekle("1")

    def tus_2(self):
        self._ekle("2")

    def tus_3(self):
        self._ekle("3")

    def tus_4(self):
        self._ekle("4")

    def tus_5(self):
        self._ekle("5")

    def tus_6(self):
        self._ekle("6")

    def tus_7(self):
        self._ekle("7")

    def tus_8(self):
        self._ekle("8")

    def tus_9(self):
        self._ekle("9")

    def tus_00(self):
        self._ekle("00")

    def toplama(self):
        self._ekle("+")

    def cikarma(self):
        self._ekle("-")

    def carpma(self):
        self._ekle("*")

    def bolme(self):
        self._ekle("/")

    def parantez_ac(self):
        self._ekle("(")

    def parantez_kapat(self):
        self._ekle(")")

    def yuzde(self):
        self._ekle("%")

    def silme(self):
        self.line_sonuc.setText("")

    def esitlik(self):
        icerik = self.line_sonuc.text()
        try:
            if "%" in icerik:
                temiz = icerik.replace("%", "")
                cevap = int(temiz) / 100
            else:
                cevap = eval(icerik)
            self.line_sonuc.setText(str(cevap))
        except Exception:
            self.line_sonuc.setText("Hatalı girdi")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = HesapMakinesi()
    pencere.show()
    sys.exit(app.exec_())
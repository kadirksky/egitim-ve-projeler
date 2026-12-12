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

        sayi_baglantilari = {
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
        }
        for etiket, fonksiyon in sayi_baglantilari.items():
            self.butonlar[etiket].clicked.connect(fonksiyon)

    def _rakam_ekle(self, karakter):
        icerik = self.line_sonuc.text()
        self.line_sonuc.setText(icerik + karakter)

    def tus_0(self):
        self._rakam_ekle("0")

    def tus_1(self):
        self._rakam_ekle("1")

    def tus_2(self):
        self._rakam_ekle("2")

    def tus_3(self):
        self._rakam_ekle("3")

    def tus_4(self):
        self._rakam_ekle("4")

    def tus_5(self):
        self._rakam_ekle("5")

    def tus_6(self):
        self._rakam_ekle("6")

    def tus_7(self):
        self._rakam_ekle("7")

    def tus_8(self):
        self._rakam_ekle("8")

    def tus_9(self):
        self._rakam_ekle("9")

    def tus_00(self):
        self._rakam_ekle("00")



    def toplama(self):
        pass

    def cikarma(self):
        pass

    def carpma(self):
        pass

    def bolme(self):
        pass

    def esitlik(self):
        pass

    def parantez_ac(self):
        pass

    def parantez_kapat(self):
        pass

    def yuzde(self):
        pass

    def silme(self):
        pass

    def kontrol(self):
        pass


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = HesapMakinesi()
    pencere.show()
    sys.exit(app.exec_())
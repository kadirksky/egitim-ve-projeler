import sys
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QInputDialog,
    QLineEdit,
)


class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ders 11 - QInputDialog")
        self.setGeometry(100, 100, 400, 300)

        layout = QVBoxLayout()

        btn_sayi = QPushButton("Sayı Gir")
        btn_sayi.clicked.connect(self.sayi_al)

        btn_tercih = QPushButton("Renk Seç")
        btn_tercih.clicked.connect(self.tercih_al)

        btn_yazi = QPushButton("Adını Gir")
        btn_yazi.clicked.connect(self.yazi_al)

        layout.addWidget(btn_sayi)
        layout.addWidget(btn_tercih)
        layout.addWidget(btn_yazi)
        self.setLayout(layout)

    def sayi_al(self):
        sayi, ok = QInputDialog.getInt(
            self,
            "Sayı Penceresi",
            "Sayı giriniz:",
            20,   # başlangıç değeri
            0,    # minimum
            100,  # maksimum
            1,    # adım
        )
        if ok:
            print("Girilen sayı:", sayi)

    def tercih_al(self):
        renkler = ["Mavi", "Kırmızı", "Sarı"]
        secim, ok = QInputDialog.getItem(
            self,
            "Renk Seçimi",
            "Bir renk seçiniz:",
            renkler,
            0,      
            False,  
        )
        if ok and secim:
            print("Seçilen renk:", secim)

    def yazi_al(self):
        metin, ok = QInputDialog.getText(
            self,
            "Metin Penceresi",
            "Adınızı girin:",
            QLineEdit.Normal,
            "",
        )
        if ok and metin:
            print("Hoş geldiniz:", metin)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = Pencere()
    pencere.show()
    sys.exit(app.exec_())
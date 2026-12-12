import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QMdiArea,
    QMdiSubWindow,
    QTextEdit,
)


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ders 15 - MDI Pencere")
        self.setGeometry(100, 100, 800, 600)

        self.sayac = 0

        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)

        menu_bar = self.menuBar()
        dosya_menu = menu_bar.addMenu("Dosya")

        yeni_pencere_act = dosya_menu.addAction("Yeni Pencere")
        buyut_act = dosya_menu.addAction("Pencereleri Büyüt")
        kucult_act = dosya_menu.addAction("Pencereleri Küçült")

        yeni_pencere_act.triggered.connect(self.aksiyon_isle)
        buyut_act.triggered.connect(self.aksiyon_isle)
        kucult_act.triggered.connect(self.aksiyon_isle)

    def aksiyon_isle(self):
        gonderen = self.sender()
        if not gonderen:
            return

        metin = gonderen.text()
        if metin == "Yeni Pencere":
            self.sayac += 1
            alt_pencere = QMdiSubWindow()
            alt_pencere.setWidget(QTextEdit())
            alt_pencere.setWindowTitle(f"Alt Pencere {self.sayac}")
            self.mdi.addSubWindow(alt_pencere)
            alt_pencere.show()
        elif metin == "Pencereleri Büyüt":
            self.mdi.tileSubWindows()
        elif metin == "Pencereleri Küçült":
            self.mdi.cascadeSubWindows()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec_())
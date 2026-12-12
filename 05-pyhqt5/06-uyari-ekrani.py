import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QMessageBox


def bilgilendirme():
    mesaj = QMessageBox()
    mesaj.setIcon(QMessageBox.Information)
    mesaj.setWindowTitle("Bilgilendirme")
    mesaj.setText("Bu bir bilgilendirme mesajıdır.")
    mesaj.setInformativeText("Ek bilgilendirme içeren yazıdır.")
    mesaj.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
    mesaj.exec_()


def ekran():
    app = QApplication(sys.argv)

    pencere = QWidget()
    pencere.setWindowTitle("Ders 8 - Uyarı Ekranı")
    pencere.setGeometry(100, 100, 200, 200)

    buton1 = QPushButton("Bilgilendirme", pencere)
    buton1.move(50, 50)
    buton1.clicked.connect(bilgilendirme)

    pencere.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    ekran()
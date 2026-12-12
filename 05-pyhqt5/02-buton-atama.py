import sys
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *

def window():
    app=QApplication(sys.argv)
    ekran = QDialog()

    #buton 1
    btn1=QPushButton(ekran)
    btn1.setText("Başlat")
    btn1.move(20,20)
    btn1.clicked.connect(btn1Tiklama)

    #buton 2
    btn2=QPushButton(ekran)
    btn2.setText("Durdur")
    btn2.move(120,20)
    btn2.clicked.connect(btn2Tiklama)

    #ekran
    ekran.setGeometry(500,500,200,50)
    ekran.setWindowTitle("Buton Tıklama Programı")
    ekran.show()
    sys.exit(app.exec_())

def btn1Tiklama():
    print("Buton 1'e Tıkladınız.")

def btn2Tiklama():
    print("Buton 2'ye Tıkladınız.")

if __name__=='__main__':
    window()
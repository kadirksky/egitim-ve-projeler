import sys
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.baslik="MenuBar Oluşturucu"
        self.sol = 50
        self.ust = 50
        self.genislik = 500
        self.boy = 400
        self.arayuz()

    def arayuz(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol,self.ust,self.genislik,self.boy)

        anaMenu=self.menuBar()
        fileMenu=anaMenu.addMenu("File")
        editMenu=anaMenu.addMenu("Edit")
        viewMenu=anaMenu.addMenu("View")
        newProject=fileMenu.addAction("Yeni Proje Oluştur",self.projeAc)
        
        
        cikisButon=QAction("Çıkış",self)
        cikisButon.setShortcut('Ctrl+C')
        cikisButon.setStatusTip("Uygulamayı Kapat")
        cikisButon.triggered.connect(self.close)
        fileMenu.addAction(cikisButon)
        
        self.show()

    def projeAc(self):
        print("Yeni Proje Açıldı.")

if __name__=='__main__':
    app = QApplication(sys.argv)
    calis=App()
    calis.show()
    sys.exit(app.exec_())
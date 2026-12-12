import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTabWidget,
    QWidget,
    QVBoxLayout,
    QPushButton,
)


class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tab Uygulaması")
        self.setGeometry(100, 100, 400, 300)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        
        self.tab1 = QWidget()
        self.tab2 = QWidget()

        self.tabs.addTab(self.tab1, "Tab 1")
        self.tabs.addTab(self.tab2, "Tab 2")

        self.tab1_arayuz()
        self.tab2_arayuz()

    def tab1_arayuz(self):
        layout = QVBoxLayout()
        buton1 = QPushButton("Tab 1 Butonu")
        buton1.clicked.connect(self.tiklama1)
        layout.addWidget(buton1)
        self.tab1.setLayout(layout)

    def tab2_arayuz(self):
        layout = QVBoxLayout()
        buton2 = QPushButton("Tab 2 Butonu")
        buton2.clicked.connect(self.tiklama2)
        layout.addWidget(buton2)
        self.tab2.setLayout(layout)

    def tiklama1(self):
        print("Tab 1 içindeki butona tıklandı")

    def tiklama2(self):
        print("Tab 2 içindeki butona tıklandı")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec_())
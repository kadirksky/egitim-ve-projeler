import sys
import zmq
from PyQt5.QtWidgets import *

class KutuphaneArayuzu(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(650,420)

        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REQ)
        self.socket.RCVTIMEO = 3000 #3 saniye bekletme
        self.socket.connect("tcp://127.0.0.1:5555")

        self.arayuz()
        self.kitaplariListele()

    def arayuz(self):
        anaDuzen = QVBoxLayout()
        
        fromDuzen = QHBoxLayout()
        self.adGiris = QLineEdit()
        self.adGiris.setPlaceholderText("Kitap Adı")
        self.yazarGiris = QLineEdit()
        self.yazarGiris.setPlaceholderText("Yazar Adı")
        self.ekleButton = QPushButton("Kitap Ekle")
        self.ekleButton.clicked.connect(self.kitapEkle)

        fromDuzen.addWidget(self.adGiris)
        fromDuzen.addWidget(self.yazarGiris)
        fromDuzen.addWidget(self.ekleButton)

        self.tablo = QTableWidget(0,4)
        self.tablo.setHorizontalHeaderLabels(["ID", "Kitap Adı" , "Yazar" , "Durum"])
        self.tablo.setColumnWidth(0, 50)   # ID
        self.tablo.setColumnWidth(1, 200)  # Kitap Adı
        self.tablo.setColumnWidth(2, 180)  # Yazar
        self.tablo.setColumnWidth(3, 100)  # Durum

        buttonDuzen = QHBoxLayout()
        self.oduncButton = QPushButton("Ödünç Al")
        self.oduncButton.clicked.connect(self.oduncAl)

        self.iadeButton = QPushButton("İade Et")
        self.iadeButton.clicked.connect(self.iadeEt)

        self.yenileButton = QPushButton("Yenile")
        self.yenileButton.clicked.connect(self.kitaplariListele)

        buttonDuzen.addWidget(self.oduncButton)
        buttonDuzen.addWidget(self.iadeButton)
        buttonDuzen.addWidget(self.yenileButton)

        anaDuzen.addWidget(self.oduncButton)
        anaDuzen.addWidget(self.iadeButton)
        anaDuzen.addWidget(self.yenileButton)
        anaDuzen.addWidget(self.tablo)
        
        anaDuzen.addLayout(fromDuzen)
        anaDuzen.addLayout(buttonDuzen)

        self.setLayout(anaDuzen)

    def sunucuyaGonder(self,veri):
        try:
            self.socket.send_json(veri)
            return self.socket.recv_json()
        except zmq.Again:
            #REQ/REP akışı bozulmasın diye tekrar yenileme
            self.socket.close()
            self.socket = self.context.socket(zmq.REQ)
            self.socket.RCVTIMEO = 3000
            self.socket.connect("tcp://127.0.0.1:5555")
            return {"durum": "hata", "mesaj" : "Sunucuya Ulaşılamadı (zaman aşımı)."}

    def seciliKitapID(self):
        satir = self.tablo.currentRow()
        if satir < 0:
            QMessageBox.warning(self,"Uyarı" , "Lütfen tablodan bir kitap seçiniz.")
            return None
        return int(self.tablo.item(satir , 0).text())
    
    
    def kitaplariListele(self):
        yanit = self.sunucuyaGonder({"islem" : "listele"})
        if yanit.get("durum") != "ok":
            QMessageBox.warning(self ,"Hata" , yanit.get("mesaj" , "Liste Alınamadı."))
            return

        kitaplar = yanit.get("kitaplar" , [])
        self.tablo.setRowCount(len(kitaplar))
        for i,k in enumerate(kitaplar):
            durumMetni = "Ödünçte" if k["oduncAlindi"] else "Müsait"
            self.tablo.setItem(i , 0 ,QTableWidgetItem(str(k["id"])))
            self.tablo.setItem(i , 1 ,QTableWidgetItem(str(k["ad"])))
            self.tablo.setItem(i , 2 ,QTableWidgetItem(str(k["yazar"])))
            self.tablo.setItem(i , 3 ,QTableWidgetItem(str(durumMetni)))

    def kitapEkle(self):
        ad = self.adGiris.text().strip()
        yazar = self.yazarGiris.text().strip()
        yanit = self.sunucuyaGonder({"islem" : "ekle", "ad" : ad, "yazar": yazar})
        if yanit.get("durum") == "ok":
            self.adGiris.clear()
            self.yazarGiris.clear()
            self.kitaplariListele()
        else: 
            QMessageBox.warning(self, "Uyarı" , yanit.get("mesaj" , "Eklenemedi."))

    def oduncAl(self):
        kitapID = self.seciliKitapID()
        if kitapID is None:
            return
        yanit = self.sunucuyaGonder({"islem" : "oduncAl", "id" : kitapID})
        if yanit.get("durum") == "ok":
            self.kitaplariListele()
        else:
            QMessageBox.warning(self, "Uyarı" , yanit.get("mesaj" , "İşlem başarısız."))

    def iadeEt(self):
        kitapID = self.seciliKitapID()
        if kitapID is None:
            return
        yanit = self.sunucuyaGonder({"islem" : "iadeEt", "id" : kitapID})
        if yanit.get("durum") == "ok":
                self.kitaplariListele()
        else:
            QMessageBox.warning(self, "Uyarı" , yanit.get("mesaj" , "İşlem başarısız."))
if __name__=="__main__":
    app = QApplication(sys.argv)
    pencere = KutuphaneArayuzu()
    pencere.show()
    sys.exit(app.exec_())
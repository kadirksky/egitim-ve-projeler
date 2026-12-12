class BankaHesabi:
    def __init__(self,name,bakiye=0.0):
        self.bakiye = bakiye
        self.hesapSahibi = name
    def paraYatir(self,tutar):
        self.bakiye +=tutar
        print("İşlem Başarılı.")

    def paraCek(self,tutar):
        if(self.bakiye < tutar):
            print("İşlem Gerçekleştirilemedi. Hesabınızda Yeterli Miktar Bulunamadı.")
        else:
            self.bakiye -= tutar
            print("İşlem Başarılı.")

hesap = BankaHesabi("Kadir Kaşkaya")

while True:
    print("1- Kullanıcı Bilgilerim\n" \
    "2- Bakiye Gör\n" \
    "3- Para Yatır\n" \
    "4- Para Çek\n" \
    "5- Çıkış")
    islem=int(input("Yapacağınız İşlemi Seçiniz: "))
    if islem==1:
        print(f"Adınız: {hesap.hesapSahibi}")
    elif islem==2:
        print(f"Bakiyeniz : {hesap.bakiye} TL.")
    elif islem==3:
        tutar=int(input("Yatıracağınız Tutarı Girin: "))
        hesap.paraYatir(tutar)
    elif islem==4:
        tutar=int(input("Çekeceğiniz Tutarı Girin: "))
        hesap.paraCek(tutar)
    elif islem==5:
        print("İyi Günler Dileriz.")
        break
    else:
        print("Hatalı Tuşlama Yaptınız.")
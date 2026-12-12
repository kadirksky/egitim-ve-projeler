musteriList={
    "ad":"Kadir",
    "Soyad":"Kaşkaya",
    "Bakiye":5000
}
msj="-------Banka-------\n" \
"1-     Para Yatırma\n" \
"2-     Para Çekme\n" \
"3-     Bakiye Sorgu\n" \
"4-     Çıkış"

while True:
    print(msj)
    islem=int(input("İşlem Seçiniz: "))
    def paraYatir(tutar):
        musteriList["Bakiye"]+=tutar
        return "İşlem Başarılı"
    def paraCek(tutar):
        if(tutar<=musteriList["Bakiye"]):
            musteriList["Bakiye"]-=tutar
            return "İşlem Başarılı."
        else:
            return "Hesabınızda Yeterli Para Yok"
    def bakiyeSorgu(bakiye):
        return bakiye
    def cikis():
        return "İyi Günler Dileriz."
    if(islem==1):
        yTutar=int(input("Yatıracağınız Tutarı Girin: "))
        sonuc=paraYatir(yTutar)
        print(sonuc)
    elif(islem==2):
        cTutar=int(input("Çekeceğiniz Tutarı Girin: "))
        sonuc=paraCek(cTutar)
        print(sonuc)
    elif(islem==3):
        sonuc=bakiyeSorgu(musteriList["Bakiye"])
        print(sonuc)
    elif(islem==4):
        print(cikis())
        break
    else:
        print("Hatalı İşlem Yapıldı")
    
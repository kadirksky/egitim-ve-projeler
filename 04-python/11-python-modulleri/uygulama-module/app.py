import db
import methods

while True:
    print("Mağazamıza Hoşgeldiniz\n" \
    "1- Yeni Ürün Ekle\n" \
    "2- Ürün Güncelle\n" \
    "3- Ürün Listele\n" \
    "4- Çıkış")
    islem=int(input("Yapacağınız İşlemi Seçiniz: "))
    if islem==1:
        name=str(input("Ürün Adı: "))
        price=int(input("Fiyatı: "))
        methods.urunEkle(name,price)
    elif islem==2:
        methods.urunleriGetir()
        index=int(input("İndex Bilgisini Girin: "))
        name=str(input("Güncel Ürün Adı: "))
        price=int(input("Güncel Fiyatı: "))
        methods.urunGuncelle(index,name,price)
    elif islem==3:
        methods.urunleriGetir()
    elif islem==4:
        print("İyi Günler Dileriz.")
        break
    else:
        print("Hatalı Tuşlama Yaptınız")
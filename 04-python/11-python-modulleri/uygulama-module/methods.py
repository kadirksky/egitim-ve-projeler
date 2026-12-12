import db
def urunEkle(name,price):
    db.urunler.append({"urunAdi":name,"fiyat":price})
    print("Ürün Eklendi.")
def urunGuncelle(index,name,price):
        db.urunler[index].update({"urunAdi":name,"fiyat":price})
def urunleriGetir():
    sayac=0
    for i in db.urunler:
        print(f"{sayac}. Index Ürün Adı : {i["urunAdi"]} Ürün Fiyatı : {i["fiyat"]}")
        sayac+=1
urunler = [
    {"urunAdi":"Hp Victus 1","fiyat":32999},
    {"urunAdi":"Lenovo","fiyat":37699},
    {"urunAdi":"Asus","fiyat":49999},
    {"urunAdi":"Monster","fiyat":45999},
    {"urunAdi":"Mac","fiyat":78599},
    {"urunAdi":"Hp Victus 2","fiyat":34999},

]
#uygulama 1
for i in urunler:
    print(f"{i.get('urunAdi')} marka ürünün fiyatı {i.get('fiyat')} Türk Lirası.")

#uygulama 2
toplam=0
for i in urunler:
    toplam+=i.get("fiyat")
print(toplam)

#uygulama 3
for i in urunler:
    if(i.get("fiyat")>35000 and i.get("fiyat")<50000):
        print(i)

#uygulama 4
arananBilgi=str(input("Aradığınız kelime: "))
for i in urunler:
    if(i.get("urunAdi").lower().find(arananBilgi.lower())>-1):
        print(i)
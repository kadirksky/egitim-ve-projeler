sayilar=[5,89,23,45,68,7,23,11,23]
isimler=["Ali","Veli","Zeki","Barış"]

sonuc=min(sayilar)
print(sonuc)
sonuc=min(isimler)
print(sonuc)
sonuc=max(sayilar)
print(sonuc)
sonuc=max(isimler)
print(sonuc)


#ekleme-append/insert
sayilar.append(34)
print(sonuc)
isimler.append("Kadir")
print(sonuc)

sayilar.insert(0,100)
sonuc=sayilar
print(sonuc)

isimler.insert(-2,"Yusuf")
sonuc=isimler
print(sonuc)

sayilar.insert(len(sayilar),100)
sonuc=sayilar
print(sayilar)

#silme-pop/remove

sayilar.pop()
sonuc=sayilar
print(sonuc)

sayilar.pop(3)
sonuc=sayilar
print(sonuc)

isimler.remove("Yusuf")
sonuc=isimler
print(sonuc)

#sıralama-sort
sayilar.sort()
sonuc=sayilar
print(sonuc)
isimler.sort()
sonuc=isimler
print(sonuc)

#sayma-count
sonuc=sayilar.count(23)
print(sonuc)
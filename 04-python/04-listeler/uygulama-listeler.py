#uygulama 1
markalar=["Toyota","BMW","Renault","Mercedes"]

#uygulama 2
sonuc=len(markalar)
print(sonuc)

#uygulama 3
print(markalar[0] + " " +markalar[-1])

#uygulama 4
markalar[2]="Togg"
sonuc=markalar
print(markalar)

#uygulama 5
sonuc="Togg" in markalar
print(sonuc)

#uygulama 6
sonuc=markalar[:2]
print(sonuc)

#uygulama 7
sonuc=markalar + ["Ford", "Citroen"]
print(sonuc)

#uygulama 8
del markalar[-1]
sonuc=markalar
print(sonuc)

#uygulama 9
ogrenciler=[["Kadir", "Kaşkaya",2010,[70,80,90]],["Barış" ,"Keskin",2011,[70,70,70]],["Yusuf","Ataç",2009,[60,60,90]]]
print(ogrenciler)

#uygulama 10
kadirYas=(2026-int(ogrenciler[0][2]))
barisYas=(2026-ogrenciler[1][2])
yusufYas=(2026-ogrenciler[2][2])
print(kadirYas," ",barisYas," ",yusufYas)

#uygulama 11
kadirT=ogrenciler[0][3][0]+ogrenciler[0][3][1]+ogrenciler[0][3][2]
barisT=ogrenciler[1][3][0]+ogrenciler[1][3][1]+ogrenciler[1][3][2]
yusufT=ogrenciler[2][3][0]+ogrenciler[2][3][1]+ogrenciler[2][3][2]
ogrencilerNotOrt=(kadirT+barisT+yusufT)/9
print(ogrencilerNotOrt)
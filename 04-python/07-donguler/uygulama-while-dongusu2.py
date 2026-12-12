#uygulama
ogrenciSayisi=int(input("Öğrenci Sayısını Giriniz: "))
ogrenciListe=[]
i=0
while(i<ogrenciSayisi):
    ogrenciNo=str(input("Öğrenci No Girin: "))
    ogrenciAdi=str(input("Öğrenci Adı: "))
    ogrenciSoyadi=str(input("Öğrenci Soyadı: "))
    ogrenciListe.append({
        "ogrenciNo":ogrenciNo,
        "ogrenciAdi":ogrenciAdi,
        "ogrenciSoyad":ogrenciSoyadi,
    })
    i+=1
print(ogrenciListe)

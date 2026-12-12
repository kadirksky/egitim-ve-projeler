#uygulama 1
ogrenciBilgi={
    101: {
        "Ad":"Kadir",
        "Soyad":"Kaşkaya",
        "DogumYili":2015,
        "Notlar":(75,85,95)
    },
    102:{
        "Ad":"Yusuf",
        "Soyad":"Ataç",
        "DogumYili":2016,
        "Notlar":(47,82,65)        
    },
    103:{
        "Ad":"Barış",
        "Soyad":"Keskin",
        "DogumYili":2000,
        "Notlar":(35,55,100)
    }
}

#uygulama 2
ogrenciNo=int(input("Öğrenci No Giriniz: "))
ogrenci=ogrenciBilgi[ogrenciNo]
ogrenciYas=2026 - ogrenci["DogumYili"]
ogrenciOrt=(ogrenci["Notlar"][0] + ogrenci["Notlar"][1] + ogrenci["Notlar"][2]) /3

print(f"{ogrenciNo} numaralı {ogrenci["Ad"]} {ogrenci["Soyad"]} ismindeki öğrencinin yaşı {ogrenciYas} ve not ortalaması {ogrenciOrt}")
import json
import time

dosyaAdi=input("Dosya Adını Giriniz (örn:dosya.json) :").strip()
try:
    with open(dosyaAdi,"r",encoding="utf-8")as dosya:
        veriler = json.load(dosya)
except FileNotFoundError:
    print("HATA - Dosya Bulunamadı.")
    raise SystemExit
except Exception:
    print("Beklenmeyen Bir Hata Oluştu")
    raise SystemExit

listeler = [deger for deger in veriler.values() if isinstance(deger,list)]
if len(listeler) < 2:
    print("HATA - JSON dosyasında en az iki adet sayı listesi bulunmalıdır.")

kume1 = set(listeler[0])
kume2 = set(listeler[1])

# Birleşim
baslangic = time.perf_counter()
birlesim = sorted(list(kume1 | kume2))
birlesimSure = time.perf_counter() - baslangic

# Kesişim
baslangic = time.perf_counter()
kesisim = sorted(list(kume1 & kume2))
kesisimSure = time.perf_counter() - baslangic

# Fark (A-B)
baslangic = time.perf_counter()
farkAB = sorted(list(kume1 - kume2))
farkABSure = time.perf_counter() - baslangic

# Fark (B-A)
baslangic = time.perf_counter()
farkBA = sorted(list(kume2 - kume1))
farkBASure = time.perf_counter() - baslangic

ciktiVerisi = {
    "kaynakDosya" : dosyaAdi,
    "kullanilanListeler" : [sorted(list(kume1)),sorted(list(kume2))],
    "islemler": {
        "birlesim" : {"sonuc" : birlesim , "gecenSureSaniye": birlesimSure},
        "kesisim" : {"sonuc" : kesisim , "gecenSureSaniye": kesisimSure},
        "farkAB" : {"sonuc" : farkAB , "gecenSureSaniye": farkABSure},
        "farkBa" : {"sonuc" : farkBA , "gecenSureSaniye": farkBASure},
    },
}
with open ("sonuclar.json" , "w" ,encoding="utf-8") as cikti:
    json.dump(ciktiVerisi , cikti , indent=4, ensure_ascii=False)

print("İşlemler Tamamlandı.")
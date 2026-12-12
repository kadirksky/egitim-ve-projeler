#Bilgilendirme 
#Kelime Ayrımındaki Kurallar
#Kelime ayrımı yapılırken noktalama işaretleri(.,!?;:\"'()-_…) kelimelerden aytı tutulmalı
#bu yüzden noktalama işaretler strip(noktalamalar) fonksiyonu ile ayırt edilmiştir.

#Cümle Ayrımındaki Kurallar
#Cümle ayrımı yapılırken ise Türkçe de cümleyi 
#bitiren noktalama işaretlerinin (.!?) sayısı kontrol edilerek 
#cümle sayısı bulunmuştur.  


import time

print("İşlem Seçiniz.")
secim = int(input("1 - Dosyadan Oku (.txt) / 2 - Metin Gir: "))

if secim == 1:
    dosyaAdi = input("Dosya Adını Giriniz (örn: dosya.txt): ").strip()
    
    try:
        with open(dosyaAdi , "r",encoding="utf-8") as dosya:
            metin = dosya.read()
    except FileNotFoundError:
        print("Dosya Bulunamadı.")
        raise SystemExit
    kaynak = dosyaAdi
elif secim == 2:
    metin = input("Metni Giriniz: ")
    kaynak = "Kullanıcı Girişi"
    dosyaAdi = "guncel-metin.txt"
else:
    print("Hatalı Tuşlama!")
    raise SystemExit

analizBaslangic = time.perf_counter()

noktalamalar = ".,!?;:\"'()-_…"
kelimeler = []

for parca in metin.split():
    hamKelime = parca.strip(noktalamalar).lower()
    if hamKelime != "":
        kelimeler.append(hamKelime)

toplamKelime = len(kelimeler)

frekans = {}
for k in kelimeler:
    if k in frekans:
        frekans[k] += 1
    else:
        frekans[k] = 1

enCokKullanilanKelime = ""
enCokKullanilanAdet = 0
for kelime , adet in frekans.items():
    if adet > enCokKullanilanAdet:
        enCokKullanilanAdet = adet
        enCokKullanilanKelime = kelime

cumleSayisi = 0
for karakter in metin:
    if karakter in ".!?":
        cumleSayisi += 1
if cumleSayisi == 0 and toplamKelime > 0:
    cumleSayisi = 1

if toplamKelime > 0:
    toplamHarf = 0
    for k in kelimeler:
        toplamHarf += len(k)
    ortalamaUzunluk = toplamHarf / toplamKelime
else:
    ortalamaUzunluk = 0

analizSure = time.perf_counter() - analizBaslangic

arananKelime = input("Aranacak Kelime: ").strip()
aranaKucuk = arananKelime.lower()

aramaBaslangic = time.perf_counter()

eslesmeSayisi = 0
for k in kelimeler:
    if k == aranaKucuk:
        eslesmeSayisi += 1
aramaSure = time.perf_counter() - aramaBaslangic



degistirmeAdeti = 0
degistimeSure = 0

if eslesmeSayisi > 0:
    onay = input(f"{arananKelime} kelimesi metinde {eslesmeSayisi} kez bulundu. Değiştirmek ister misiniz? (e/h)") 
    if onay == "e":
        yeniKelime = input("Yeni Kelimeyi Giriniz: ").strip()

        degistirmeBaslangic = time.perf_counter()  
        yeniParcalar = []
        for kelime in metin.split(" "):
            hedefKelime = kelime.strip(noktalamalar).lower()
            if hedefKelime == aranaKucuk:
                bastakiChar = ""
                sondakiChar = ""
                for ch in kelime:
                    if ch in noktalamalar:
                        bastakiChar += ch
                    else: 
                        break
                for ch in reversed(kelime):
                    if ch in noktalamalar:
                        sondakiChar = ch + sondakiChar
                    else :
                        break
                yeniParcalar.append(bastakiChar + yeniKelime + sondakiChar)
                degistirmeAdeti += 1
            else:
                yeniParcalar.append(kelime)
        guncelMetin = " ".join(yeniParcalar)
        degistimeSure = time.perf_counter() - degistirmeBaslangic

        with open(dosyaAdi , "w" ,encoding="utf-8") as file:
            file.write(guncelMetin)

rapor = (
    f"Kaynak : {kaynak}\n"
    f"Toplam Kelime Sayısı : {toplamKelime}\n"
    f"En Sık Kullanılan Kelime : {enCokKullanilanKelime}\n"
    f"Cümle Sayısı : {cumleSayisi}\n"
    f"Ortalama Kelime Uzunluğu : {ortalamaUzunluk}\n"
    f"Aranan Kelime : {arananKelime}\n"
    f"Eşleşme Sayısı : {eslesmeSayisi}\n"
    f"Değiştirilen Kelime Sayısı: {degistirmeAdeti}\n"
    f"Analiz Süresi : {analizSure}\n"
    f"Değiştirme Süresi : {degistimeSure}\n"

)
with open("operation_report.txt" ,"w", encoding="utf-8") as raporDosyasi:
    raporDosyasi.write(rapor)

print("İşlem Tamamlandı. Sonuçlar 'operation_report.txt' Dosyasına Kaydedilmiştir.")
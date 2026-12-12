import time 

kucukAlfabe = list("abcçdefgğhıijklmnoöprsştuüvyz")
buyukAlfabe = list("ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ") 

tersKucuk = list(reversed(kucukAlfabe))
tersBuyuk = list(reversed(buyukAlfabe))

kucukEslesme = {}
for i in range(len(kucukAlfabe)):
    kucukEslesme[kucukAlfabe[i]] = tersKucuk[i]

buyukEslesme = {}
for i in range(len(buyukAlfabe)):
    buyukEslesme[buyukAlfabe[i]] = tersBuyuk[i]

def atbashDonustur(metin):
    sonuc = ""
    for karakter in metin:
        if karakter in kucukEslesme:
            sonuc += kucukEslesme[karakter]
        elif karakter in buyukEslesme:
            sonuc += buyukEslesme[karakter]
        else:
            sonuc += karakter
    return sonuc

print("1 - Metni Şifrele")
print("2 - Şifreli Metni Çöz")
secim = int(input("İşlem Seçiniz (1/2): ").strip())
if secim == 1:
    islemTuru = "Şifreleme" 
    varsayilanCikti = "sifreli-metin.txt"
elif secim == 2:
    islemTuru = "Şifre Çözme"
    varsayilanCikti = "cozulmus-metin.txt"
else:
    print("Hatalı Tuşlama")
    raise SystemExit

girisDosyasi = input("Giriş Dosya Adını Giriniz: ").strip()

try: 
    with open(girisDosyasi , "r", encoding="utf-8") as file:
        metin = file.read()
except FileNotFoundError:
    print("Dosya Bulunamadı.")
    raise SystemExit

cikisDosyasi = input("Çıkış Dosya Adını Giriniz: ")
if cikisDosyasi == "":
    cikisDosyasi = varsayilanCikti

baslangic = time.perf_counter()
donusmusMetin = atbashDonustur(metin)
gecenSure = time.perf_counter() - baslangic

with open (cikisDosyasi , "w" , encoding="utf-8") as file:
    file.write(donusmusMetin)

raporDosyasi = "atbash-rapor.txt"
rapor = (
    f"İşlem Türü : {islemTuru}\n"
    f"Giriş Dosyası : {girisDosyasi}\n"
    f"Çıkış Dosyası : {cikisDosyasi}\n"
    f"Geçen Süre: {gecenSure:.8f} saniye\n"
)
with open(raporDosyasi,"w", encoding="utf-8") as file:
    file.write(rapor)

print(f"İşlem Tamalandı. Çıktı {cikisDosyasi} , Rapor {raporDosyasi} Dosyasına Kaydedildi.")
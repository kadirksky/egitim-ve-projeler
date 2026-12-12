def selamlama(isim = "Kullanıcı",mesaj="İyi Günler"):
    return f"{mesaj} {isim}"

sonuc=selamlama("Kadir","Merhaba")
print(sonuc)
sonuc=selamlama("Yusuf")
print(sonuc)
sonuc=selamlama("Yusuf","Selam")
print(sonuc)
sonuc=selamlama()
print(sonuc)

def toplam(a,b):
    return a+b

def cikar(a,b):
    return a - b
def islem(a,b,secim=toplam):
    return secim(a,b)

sonuc = islem(10,20,cikar)
print(sonuc)

sonuc = islem(10,20,toplam)
print(sonuc)
#uygulama 1
alinanKelime=str(input("İstediğiniz Kelimeyi Giriniz: "))
alinanTekrar=int(input("Kaç Defa Tekrar Etsin: "))
def yazdir(kelime,tekrar):
    for i in range(tekrar):
        print(kelime)
        i+=1
yazdir(alinanKelime,alinanTekrar)

#uygulama 2
kisaKenar=int(input("Dikdörtgenin Kısa Kenar Uzunluğu: "))
uzunKenar=int(input("Dikdörtgenin Uzun Kenar Uzunluğu: "))
def dikdortgenAlan(kKenar,uKenar):
    return kKenar * uKenar
print("Alan: ",dikdortgenAlan(kisaKenar,uzunKenar))
def dikdortgenCevre(kKenar,uKenar):
    return (kKenar + uKenar) * 2
print("Çevre: ",dikdortgenCevre(kisaKenar,uzunKenar))

#uygulama 3
def yaziTura():
    import random
    sonuc= random.random()
    if(sonuc < 0.5):
        return "Yazı"
    else:
        return "Tura"
print(yaziTura())
print(yaziTura())
print(yaziTura())

#uygulama 4
sayi1=int(input("1. sayıyı giriniz: "))
sayi2=int(input("2. sayıyı giriniz: "))
def asalBul(s1,s2):
    for i in range(s1,s2+1):
        if(i>1):
            for j in range(2,i):
                if(i%j==0):
                    break
            else:
                print(i)
asalBul(sayi1,sayi2)
#uygulama 5
bolenler=[]
def tamBolenleriBul(sayi):
    for i in range(1,sayi):
        if(sayi % i ==0):
            bolenler.append(i)
    return bolenler
print(tamBolenleriBul(20))
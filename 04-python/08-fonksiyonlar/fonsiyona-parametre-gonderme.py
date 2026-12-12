sayi1=int(input("1. sayıyı giriniz: "))
sayi2=int(input("2. sayıyı giriniz: "))
def carp(a,b):
    return a*b
print("Çarpımları",carp(sayi1,sayi2))

def yasHesapla(dogumYili):
    import datetime
    yil=datetime.datetime.now().year
    return yil-dogumYili
    

def emekliligeKacYilKaldi(dogumYili,isim):
    yas=yasHesapla(dogumYili)
    kalanSure=65 - yas
    if(kalanSure>0):
        return (f"{isim}, Şu kadar yılınız daha var {kalanSure}.")
    else:
        return (f"{isim} , emekli değilseniz istediğiniz anda olabilirsiniz.")

print(emekliligeKacYilKaldi(1943,"Mehmet"))
print(emekliligeKacYilKaldi(2007,"Kadir"))
print(emekliligeKacYilKaldi(1972,"Mehmet"))

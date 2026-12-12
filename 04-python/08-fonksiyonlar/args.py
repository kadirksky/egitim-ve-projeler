# def toplam(a,b):
#     return a+b

# sonuc= toplam(10,20)
# sonuc= toplam(10,20,30)   hata verir
# sonuc= toplam(10,20,30,40)    hata verir

def toplam(*args):  #istenilen sayıda parametre alınımı
    print(args)
    print(type(args))
    sonuc=0
    for i in args:
        sonuc+=i
    return sonuc

sonuc= toplam(10,20)
print(sonuc)
sonuc= toplam(10,20,30)
print(sonuc)
sonuc= toplam(10,20,30,40)
print(sonuc)

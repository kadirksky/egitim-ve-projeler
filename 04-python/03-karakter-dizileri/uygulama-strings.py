title = "Python ile Programalama Dersleri"

#uygulama 1
uzunluk = len(title)
print("Title Değişkeninin Uzunluğu : " + str(uzunluk))

#uygulama 2
msj = title[0:6]
print(msj)

#uygulama 3
ilkBes = title[0:5]
sonBes = title[uzunluk-5:uzunluk]
print(ilkBes + " " + sonBes)

#uygulama 4
msj=title[::-1]
print(msj)

#uygulama 5
ad=str(input("Adınızı Giriniz: "))
soyad=str(input("Soyadınızı Giriniz: "))
not1=int(input("1. Notunuzu Giriniz: "))
not2=int(input("1. Notunuzu Giriniz: "))
ortalama = (not1 + not2)/2
msj=f"{ad} {soyad} isimli öğrencinin 1. notu {not1}, 2. notu {not2} ve ortalaması {ortalama}"
print(msj)
a,b,c = 4,8,(12,2)

#uygulama 1: Kullanıcıdan alınan 2 sayının çarpımı ile a,b,c toplamının farkı kaçtır?
sayi1=int(input("1. sayıyı giriniz: "))
sayi2=int(input("2. sayıyı giriniz: "))
carpim = sayi1 * sayi2
toplam = a + b + c[0] + c[1]
sonuc = carpim - toplam 
print(carpim , " - ",toplam," = " ,sonuc)

#uygulama 2 
sonuc = (c[0] + c[1])// b
print(sonuc)

#uygulama 3
toplam = a + b + c[0] + c[1]
sonuc = toplam % 7
print(sonuc)

#uygulama 4
sonuc = b ** a
print(sonuc)

#uygulama 5
a, *b, c=(2,4,6,8,13)
sonuc = c ** 3
print(sonuc)

#uygulama 6
a, b, *c = (2,4,6,8,13)
sonuc = c
print(sonuc)
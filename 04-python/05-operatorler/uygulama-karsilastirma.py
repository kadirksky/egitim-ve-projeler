#uygulama 1
sayi1 = int(input("1. Sayıyı Giriniz: "))
sayi2 = int(input("2. Sayıyı Giriniz: "))
sonuc = (sayi1 > sayi2)
print(f"{sayi1} sayısı {sayi2} sayısından büyük mü? = {sonuc}")

#uygulama 2
sayi=int(input("Bir sayı giriniz: "))
sonuc = (sayi % 2 ==0)
print(f"{sayi} çift mi? = {sonuc}")

#uygulama 3
not1=int(input("1. Notunuzu Giriniz: "))
not2=int(input("2. Notunuzu Giriniz: "))
not3=int(input("3. Notunuzu Giriniz: "))
ortalama = (not1+not2+not3) / 3
print(f"Öğrencinin not ortlaması {round(ortalama)} , başarı durumu {ortalama >=50}")
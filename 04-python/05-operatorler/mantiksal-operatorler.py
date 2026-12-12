sayi1=int(input("Bir sayı giriniz: "))
sonuc=(sayi1 > 0 and sayi1 % 2 == 0)
print("Seçtiğiniz sayı hem pozitif hem de çift mi? => ",sonuc)

sonuc= (sayi1 < 0 or sayi1 % 2 == 0)
print("Seçtiğiniz sayı negatif ya da çift mi?",sonuc)

sonuc= (sayi1 < 0 or sayi1 % 2 == 1)
print("Seçtiğiniz sayı negatif ya da tek mi?",sonuc)

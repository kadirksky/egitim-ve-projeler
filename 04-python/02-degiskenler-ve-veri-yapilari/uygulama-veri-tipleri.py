#Yarıçapı verilen dairenin alan ve çevre hesabı
yaricap = 4
pi = 3.14
alan = pi * (yaricap**2)
cevre = 2 * pi * yaricap
print("Yarıçapı ", yaricap ," olan daireni Alanı: ",alan," Çevresi: ",cevre)


#Klavyeden girilen km bilgisini mil cinsinden hesaplama
km = float(input("Km giriniz: "))
mil = km / 1.609344
mil = round(mil , 3)
print(km, "Km = ",mil, " Mil'dir")
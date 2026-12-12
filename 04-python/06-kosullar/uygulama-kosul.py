#uygulama 1
benzinUcreti=72.3
dizelUcreti=89.6
lpgUcreti=42.99

toplamYakitUcreti=0
ortalamaYakitTuketimi=float(input("100 Km deki ortalama yakıt tüketimi miktarını giriniz: "))
gidilecekYol=float(input("Gidilecek Yol Mesafesi: "))
yakitTipi=str(input("Yakıt Tipini Giriniz: "))

toplamYakitTuketimi = gidilecekYol * (ortalamaYakitTuketimi /100)

if(yakitTipi == "benzin"):
    toplamYakitUcreti=benzinUcreti*toplamYakitTuketimi
    print("Toplam Ücret: ",round(toplamYakitUcreti,3))
elif(yakitTipi == "dizel"):
    toplamYakitUcreti=dizelUcreti*toplamYakitTuketimi
    print("Toplam Ücret: ",round(toplamYakitUcreti,3))
elif(yakitTipi == "lpg"):
    toplamYakitUcreti=lpgUcreti*toplamYakitTuketimi
    print("Toplam Ücret: ",round(toplamYakitUcreti,3))
else:
    print("Yanlış Yakıt Tipi")


#uygulama 2
not1=int(input("1. Yazılı Notunuzu Girin: "))
not2=int(input("2. Yazılı Notunuzu Girin: "))
sozlu=int(input("Sözlü Notunuzu Girin: "))
ortalama=(not1+not2+sozlu)/3

if(ortalama>=0 and ortalama<25):
    print("Ders Notunuz: 0")
elif(ortalama>=25 and ortalama<45):
    print("Ders Notunuz: 1")
elif(ortalama>=45 and ortalama<55):
    print("Ders Notunuz: 2")
elif(ortalama>=55 and ortalama<70):
    print("Ders Notunuz: 3")
elif(ortalama>=70 and ortalama<85):
    print("Ders Notunuz: 4")
elif(ortalama>=85 and ortalama<=100):
    print("Ders Notunuz: 5")
else:
    print("Hatalı Giriş Yaptınız")
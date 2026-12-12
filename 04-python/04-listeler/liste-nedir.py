kurum= "Gençlik ve Spor Bakanlığı".split() #str to list

print(type(kurum))
print(kurum)
print(kurum[0])
print(kurum[1])
print(kurum[2])
print(kurum[3])

sayilar = [1,2,3,4,5]
isimler = ["Kadir","Esat","Yusuf"]

print(type(sayilar))
print(type(sayilar[0]))

print(type(isimler))
print(type(isimler[0]))

ogrenci=["Kadir","Kaşkaya", 48,76,58]
print(ogrenci[0]+ " " +ogrenci[1] )
ortalama=(ogrenci[2]+ogrenci[3]+ogrenci[4])/3
print(ortalama)

ogrenciler=[["Kadir","Kaşkaya", 48,76,58],["Murat","Kaşkaya", 58,96,58]]
print(ogrenciler[0][0])
print(ogrenciler[1][0])
#uygulama 1
baslangicDegeri=int(input("Başlangıç Değerini Giriniz: "))
bitisDegeri=int(input("Bitiş Değerini Giriniz: "))
while(baslangicDegeri < bitisDegeri):
    if(baslangicDegeri % 2 ==0):
        print(baslangicDegeri)
    baslangicDegeri +=1

#uygulama 2
i=100
while(i>=1):
    print(i)
    i-=1

#uygulama 3
sayilar=[]
while(i<5):
    sayi=int(input("Sayı Giriniz: "))
    sayilar.append(sayi)
    i+=1
# x=0
# while(x<len(sayilar)):
#     print(sayilar[x])
#     x+=1
sayilar.sort()
print(sayilar)

#uygulama 4
username=""
while(username==""):
    username=str(input("Kullanıcı Adı Giriniz:"))

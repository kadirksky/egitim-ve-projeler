sayilar=[3,5,7,2,12,32,45]

#uygulama 1
for i in sayilar:
    print(i)

#uygulama 2
for i in sayilar:
    if(i%3==0):
        print(i)

#uygulama 3
toplam=0
for i in sayilar:
    toplam+=i
print(toplam)

#uygulama 4
urunler = ["samsung s24","samsung s22","iphone 15","iphone 14"]
for i in urunler:
    if(i.startswith("iphone")):
        print(i)

#uygulama 5
sayac=0
for i in urunler:
    if(i.startswith("samsung")):
        sayac+=1
print(sayac)

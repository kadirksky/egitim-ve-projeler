customers=["kadirkaskaya","bariskeskin","yusufatac","ahmetyilmaz"]
orderTotal=[15000,40000,35000,10000]

#uygulama 1
customers.append("kadirkaskaya")
orderTotal.append(35000)
sonuc=customers
print(sonuc)
sonuc=orderTotal
print(sonuc)

#uygulama 2
customers.pop()
sonuc=customers
print(sonuc)
orderTotal.pop()
sonuc=orderTotal
print(sonuc)

#uygulama 3
print(customers[0] +" isimli kullanıcının sipariş tutarı: ",orderTotal[0] , " liradır.")
print(customers[1] +" isimli kullanıcının sipariş tutarı: ",orderTotal[1] , " liradır.")
print(customers[2] +" isimli kullanıcının sipariş tutarı: ",orderTotal[2] , " liradır.")
print(customers[3] +" isimli kullanıcının sipariş tutarı: ",orderTotal[3] , " liradır.")

#uygulama 4
customers.sort()
sonuc=customers
print(sonuc)

#uygulama 5
orderTotal.sort()
orderTotal.reverse()
sonuc=orderTotal
print(orderTotal)

#uygulama 6
sonuc=min(orderTotal)
print(sonuc)

#uygulama 7
customers.count("kadirkaskaya")
sonuc=customers
print(sonuc)

#uygulama 8
customers.remove("bariskeskin")
sonuc=customers
print(sonuc)

#uygulama 9
customers.clear()
orderTotal.clear()
print(customers)
print(orderTotal)

#uygulama 10
username= str(input("Müşteri adı: "))
toplam= int(input("Toplam sipariş tutarı: "))
customers.append(username)
orderTotal.append(toplam)
print(customers)
print(orderTotal)
myList=[1,2,3,4]
myTuple=(1,2,3,4,3)

print(type(myList))
print(type(myTuple))

myList[0] = 2
# myTuple[0]= 2       hata verir

sonuc=myTuple
print(sonuc)
sonuc=myList
print(sonuc)

myList.append(5)
print(sonuc)

sonuc=myTuple.count(3)
print(sonuc)
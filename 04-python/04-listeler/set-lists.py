meyveler = {"elma","karpuz","muz"}
meyveler2 = {"elma","karpuz","muz","kavun"}



# sonuc = meyveler[0]

sonuc = "karpuz" in meyveler
print(sonuc)

sonuc=meyveler
print(sonuc)

meyveler.add("mango")
print(sonuc)

meyveler.update(meyveler2)
print(sonuc)

# meyveler.remove("vişne")  #hata verir
meyveler.discard("armut")
print(sonuc)

meyveler.pop()
print(sonuc)

meyveler.clear()
print(sonuc)


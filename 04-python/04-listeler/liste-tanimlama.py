programlamaDilleri=["Python","C++","SQL","Java"]

sonuc = programlamaDilleri
print(sonuc)
sonuc = type(programlamaDilleri)
print(sonuc)
sonuc=programlamaDilleri[0:2]
print(sonuc)

#update
programlamaDilleri[-1] = "JavaScript"

sonuc=programlamaDilleri
print(sonuc)
sonuc=len(programlamaDilleri)
print(sonuc)
sonuc=programlamaDilleri + ["Go","Delphi"]
print(sonuc)

sonuc = "Python" in programlamaDilleri
print(sonuc)
sonuc = "C#" in programlamaDilleri
print(sonuc)

del programlamaDilleri[0]
sonuc=programlamaDilleri
print(sonuc)

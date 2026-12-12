kursAdi="BTK Akademi ile Python Dersleri"
website="https://www.btkakademi.gov.tr/"

#soru 1: ' BTK Akademi ' karakter dizisindeki başta ve sondaki boşlukları silme
 
msj= ' BTK Akademi '.strip()
print(msj)

#soru 2
msj=kursAdi.lower()
print(msj)

#soru 3
msj=website.count('.')
print(msj)

#soru 4
msj=website.startswith("https")
print(msj)

#soru 5
msj=website.endswith("tr")
print(msj)

#soru 6: kursAdi tamamen boşluklardan mı oluşuyor?
msj=kursAdi.isalpha()
print(msj)

#soru 7: tüm boşlukları - ile değiştirme
msj=kursAdi.replace(' ','-').lower()

#soru 8
msj=kursAdi.replace('Python','ReactJs')
print(msj)

#soru 9
msj = website.find('www')
print(msj)

#soru 10
msj=kursAdi.split()
print(msj)
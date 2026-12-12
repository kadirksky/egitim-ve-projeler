ad = "Kadir"
soyad = "Kaşkaya"
yas = 19
boy = 175
kilo = 73.5
eyeColor="Brown"

#string concat
msj = "My name is " + ad + " " + soyad + " " + str(yas) + " years old" 
print(msj)

#string format
msj="My name is {} {}. My weight is {} kg".format(ad,soyad,kilo)
print(msj)
msj="My name is {0} {1}. My height is {2} cm".format(ad,soyad,boy)
print(msj)
msj="My name is {a} {s}. My eye color is {e}".format(a=ad,s=soyad,e=eyeColor)
print(msj)

#f-string
msj=f"My name is {ad} {soyad}. My weight is {kilo}"
print(msj)
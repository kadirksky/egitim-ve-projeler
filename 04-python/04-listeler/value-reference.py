#value types
x=10
y=20
x=y     #   değişkenin içeriği kopyalandı
y=30
print(x,y)

#reference types
a = [25,50]
b = [5000,6000]
a=b     #   adres kopyalandı
print(a,b)

#liste kopyalama
listeA=[10,20]
listeB=listeA.copy()     #1. Yöntem
listeC=list(listeA)      #2. Yöntem
print(listeA,listeB,listeC)
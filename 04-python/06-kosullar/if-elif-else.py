email="admin@gmail.com"
parola="12345"

girilenEMail=str(input("E-Mailinizi Giriniz: "))
girilenParola=str(input("Parolanızı Giriniz: "))
if(girilenEMail != email):
    print("E-Mail Yanlış")
elif(girilenParola != parola):
    print("Parola Yanlış")
else:
    print("Giriş Başarılı")

x=10
y=20

if(x < y):
    print("x y den küçüktür")
elif(y < x):
    print("y x den küçüktür")
else:
    print("x y ye eşittir")
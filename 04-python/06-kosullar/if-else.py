if(True):
    print("merhaba")

sonuc= 3>5 
if(sonuc):
    print("Hello")
else: 
    print("Bye")

email="admin@gmail.com"
parola="12345"

girilenEMail=str(input("E-Mailinizi Giriniz: "))
girilenParola=str(input("Parolanızı Giriniz: "))
if(email==girilenEMail and girilenParola==parola):
    print("Giriş Başarılı")
else:
    print("Giriş Başarısız")

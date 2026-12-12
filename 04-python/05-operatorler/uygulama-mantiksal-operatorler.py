#uygulama 1
yas = int(input("Yaşınızı giriniz: "))
veliIzin= True
sonuc = (yas>18 or veliIzin==True)
print(f"Bu kişi çalışabilir mi? => {sonuc}")

#uygulama 2
dersNotu=int(input("Ders Notunuzu Giriniz: "))
sonuc = (dersNotu >= 50 and dersNotu <= 100)
print("Dersi Geçme Durumu : ",sonuc)

#uygulama 3
notOrtalama=int(input("Ortalamanızı Giriniz: "))
zayifSayisi=int(input("Zayıf Ders Sayınızı Giriniz (Yoksa 0 Giriniz): "))
sonuc=(notOrtalama>=70) and (zayifSayisi==0)
print(f"Teşekkür belgesi alabilir misin => {sonuc}")
sonuc=(notOrtalama>=85) and (zayifSayisi==0)
print(f"Takdir belgesi alabilir misin => {sonuc}")

#uygulama 4
egitim = "lise"
sigaraİcme = False

sonuc = (egitim == "önlisans" or egitim == "lisans") and (not(sigaraİcme))
print(f"İşe girebilir misiniz => {sonuc}")

#uygulama 5
eMail="admin@gmail.com"
userName="admin1122"
parola="12345"

girilenBilgi =str(input("E-Mail ya da Kullanıcı Adınızı Giriniz: "))
girilenSifre =str(input("Parolanızı Giriniz: "))
sonuc = (girilenBilgi == eMail or girilenBilgi == userName) and (girilenSifre == parola)
print(f"Sisteme Erişme Durumu =>{sonuc}")


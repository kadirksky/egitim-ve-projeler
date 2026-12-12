msj="1-     Not Gir\n" \
"2-     Notları Göster\n" \
"3-     Notları Kayıt Et\n" \
"4-     Çıkış\n"

def notGir():
    ad=input("Adınızı Giriniz:")
    soyad=input("Soyadınızı Giriniz:")
    not1=(input("1. Notunuzu Giriniz: "))
    not2=(input("2. Notunuzu Giriniz: "))
    not3=(input("3. Notunuzu Giriniz: "))
    with open("sinav-notlari.txt","a",encoding="utf-8") as file:
        file.write(ad + " " + soyad + " :" + not1 + "," + not2 + "," + not3 + "\n")

def notGoster():
    with open("sinav-notlari.txt","r",encoding="utf-8") as file:
        for i in file:
            print(notHesapla(i))

def notHesapla(satir):
    satir = satir[:-1]
    liste=satir.split(":")
    ogrenciAdi=liste[0]
    notlar=liste[1].split(",")
    
    not1=int(notlar[0])
    not2=int(notlar[1])
    not3=int(notlar[2])

    ortalama=(not1+not2+not3)/3
    return f"Öğrencinin Adı {ogrenciAdi} : {ortalama}\n"
def notKaydet():
    with open("sinav-notlari.txt","r",encoding="utf-8") as file:
        liste=[]

        for satir in file:
            liste.append(notHesapla(satir))    
        with open("sinav-kayitlari.txt","w",encoding="utf-8")as file2:
            file2.writelines(liste)
def cikis():
    print("İyi Günler Dileriz.")
while True:
    print(msj)
    islem=int(input("Bir İşlem Seçiniz: "))
    if islem==1:
        notGir()
    elif islem==2:
        notGoster()
    elif islem==3:
        notKaydet()
    elif islem==4:
        cikis()
        break
    else:
        print("Hatalı Giriş Yaptınız.")
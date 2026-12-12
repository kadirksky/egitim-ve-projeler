musteriAd = "Kadir"
musteriSoyad ="Kaşkaya" 
musteriTel = "05555555555" 
musteriEPosta = "pythonyazan@gmail.com"
musteriSehir = "Sivas"

urun1Adi= "Kablosuz Mouse"
urun1Fiyat = 500

urun2Adi= "Oyun Kolu"
urun2Fiyat = 700

urun3Adi= "Playstation"
urun3Fiyat = 25000

toplamOdenenUcret = urun1Fiyat + urun2Fiyat + urun3Fiyat
print("Toplam Ödenen Ücret: "+ str(toplamOdenenUcret))

alinanKDV = toplamOdenenUcret * 0.18
print("Toplam Alınan KDV Ücreti: "+ str(alinanKDV))
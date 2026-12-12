class Product:
    # attribute, property
    def __init__(self,name,price,isActive):
        print("Nesne Oluşturuldu")
        self.urunAdi = name
        self.fiyat = price
        self.isActive=isActive

    # instance method
    def intro(self):
        return f"Ürün Adı {urun.urunAdi} Ürün Fiyatı {urun.fiyat}"
    def kdvFiyat(self):
        return self.fiyat * 1.20

    
p1=Product("Iphone 15",85000,True)    
p2=Product("Samsung S25",50000,False)
p3=Product("İphone 18",150000,True)
p4=Product("Samsung S25+",60000,True)

urunler=[p1,p2,p3,p4]

for urun in urunler:
    if urun.isActive:
        print(urun.intro())
        print(f"KDV dahil Fiyatı: {urun.kdvFiyat()}")


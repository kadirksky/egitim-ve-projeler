yemekTarifi = {
    "yemekAdi":"Musakka",
    "yemekTarifi": "Tarif aciklama",
    "yemekFoto": "1.jpg"
}

#access items
sonuc = yemekTarifi.get("yemekTarifi")
print(sonuc)
sonuc = yemekTarifi.keys()
print(sonuc)
sonuc = yemekTarifi.values()
print(sonuc)
sonuc = yemekTarifi.items()
print(sonuc)

#update items
sonuc=yemekTarifi["yemekFoto"] = "2.jpg"
print(sonuc)
yemekTarifi.update({"yemekAdi" : "Mantı"})
print(yemekTarifi)
yemekTarifi.update({"yemekAdi2" : "Etliekmek"})
print(yemekTarifi)

#delete items
sonuc=yemekTarifi
yemekTarifi.pop("yemekFoto")
print(sonuc)
yemekTarifi.popitem()
print(sonuc)
yemekTarifi.clear()
print(sonuc)

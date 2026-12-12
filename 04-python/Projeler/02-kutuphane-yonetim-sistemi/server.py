import json
import os
import zmq

DOSYA_ADI = "kutuphane.json"


def verileriYukle():
    if not os.path.exists(DOSYA_ADI):
        varsayilan = [
            {"id": 1,"ad": "Nutuk", "yazar": "Mustafa Kemal Atatürk" , "oduncAlindi" : False},
            {"id": 2,"ad": "Kürk Mantolu Madonna", "yazar": "Sebahattin Ali", "oduncAlindi": False},
        ]
        verileriKaydet(varsayilan)
        return varsayilan
    with open(DOSYA_ADI , "r", encoding="utf-8") as file:
        return json.load(file)

def verileriKaydet(kitaplar):
    with open(DOSYA_ADI , "w" ,encoding="utf-8") as file:
        json.dump(kitaplar , file , indent=4 , ensure_ascii=False)

def istekİsle(istek):
    kitaplar = verileriYukle()
    islem = istek.get("islem")

    if islem == "listele":
        return {"durum" : "ok", "kitaplar" : kitaplar}
    elif islem == "ekle":
        ad = istek.get("ad","").strip()
        yazar = istek.get("yazar","").strip()
        if not ad or not yazar:
            return {"durum": "hata","mesaj":"Kitap adı ve yazar boş olamaz"}

        yeniID = max([k["id"] for k in kitaplar] ,default=0) + 1
        yeniKitap = {
            "id" : yeniID,
            "ad" : ad,
            "yazar" : yazar,
            "oduncAlindi" : False,
        }
        kitaplar.append(yeniKitap)
        verileriKaydet(kitaplar)
        return {"durum" : "ok", "mesaj" : f"{ad} eklendi"}

    elif islem == "oduncAl":
        kitapID = istek.get("id")
        for kitap in kitaplar:
            if kitap["id"] == kitapID:
                if kitap["oduncAlindi"]==True:
                    return {"durum" : "hata" , "mesaj" : "Bu kitap zaten ödünç alınmış."}
                kitap["oduncAlindi"] = True
                verileriKaydet(kitaplar)
                return {"durum": "ok", "mesaj" : f"{kitap['ad']} ödünç verilmiştir."}
        return {"durum" : "hata" , "mesaj" : "Kitap Bulunamadı."}

    elif islem == "iadeEt":
        kitapID = istek.get("id")
        for kitap in kitaplar:
            if kitap["id"] == kitapID:
                if not kitap["oduncAlindi"]:
                    return {"durum" : "hata" , "mesaj" : "Bu kitap zaten kütüphanede."}
                kitap["oduncAlindi"] = False
                verileriKaydet(kitaplar)
                return {"durum" : "ok" , "mesaj" : f"{kitap['ad']} iade edilmiştir."}
        return {"durum" : "hata", "mesaj" : "Kitap Bulunamadı."}

    else:
        return {"durum" : "hata" , "mesaj" : "Bilinmeyen İşlem."}

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")
print("Kütüphane Sunucusu 5555 portuda çalışıyor...")

while True:
    mesaj = socket.recv_json()
    yanit = istekİsle(mesaj)
    socket.send_json(yanit)
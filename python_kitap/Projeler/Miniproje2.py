uyeler = []
kitaplar = []

def uye_ekle(ad:str,soyad:str,yas:int,alinan_kitap="Yok"):
    global uyeler
    uyeler.append({"Ad": ad, "Soyad":soyad, "Yaş":yas,"Alınan kitap":alinan_kitap})
    print(f"{ad} {soyad} kişisi kaydedildi")

def kitap_ekle(kitap_isim:str,sayfa_sayisi:int,durum:bool,alan_kisi="Kimse Almadı"):
    global kitaplar
    kitaplar.append({"Kitap ismi":kitap_isim,"Sayfa Sayısı":sayfa_sayisi,"Durum":durum,"Alan Kişi":alan_kisi})
    print(f"{kitap_isim} kitabı kaydedildi!")

def odunc_al(isim:str,kitap:str):
    #global alan_kisi
    alan_kisi = ""
    global uyeler,kitaplar
    for i in uyeler:
        if i["Ad"] == isim:
            alan_kisi = i["Ad"] + " " + i["Soyad"]
            i["Alınan kitap"] = kitap
        else:
            pass
    for i in kitaplar:
        if i["Kitap ismi"] == kitap:
            i["Durum"] = False
            i["Alan Kişi"] = alan_kisi
        else:
            pass

def kitap_sorgula(kitap:str):
    global kitaplar
    for i in kitaplar:
        if i["Kitap ismi"] == kitap:
            if i["Durum"] == True:
                print(f"{kitap} isimli kitap mevcuttur!")
            else:
                print(f"{kitap} isimli kitap {i["Alan Kişi"]} tarafindan alınmıştır!")
        else:
            pass

def geri_ver(kitap:str):
    global kitaplar,uyeler
    for i in kitaplar:
        if i["Kitap ismi"] == kitap:
            i["Alan Kişi"] = "Kimse Almadı"
            i["Durum"] = True
        else:
            pass
    for i in uyeler:
        if i["Alınan kitap"] == kitap:
            i["Alınan kitap"] = "Yok"
        else:
            pass

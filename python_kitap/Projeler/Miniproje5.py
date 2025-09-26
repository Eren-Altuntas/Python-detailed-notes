class Kitap:
    def __init__(self, baslik, yazar, yil, mevcut: bool = True):
        self.baslik = baslik
        self.yazar = yazar
        self.yil = yil
        self.mevcut = mevcut

    def bilgi(self):
        return f"'{self.baslik}' - {self.yazar} ({self.yil}) | Mevcut: {'Evet' if self.mevcut else 'Hayır'}"

    def odunc_al(self):
        if self.mevcut:
            self.mevcut = False
            return f"'{self.baslik}' kitabını ödünç aldınız."
        else:
            return f"Üzgünüz, '{self.baslik}' kitabı şu anda mevcut değil."

    def iade_et(self):
        if not self.mevcut:
            self.mevcut = True
            return f"'{self.baslik}' kitabını iade ettiniz."
        else:
            return f"'{self.baslik}' kitabı zaten kütüphanede mevcut."


class Uye:
    def __init__(self, isim, uye_no):
        self.isim = isim
        self.uye_no = uye_no
        self.odunc_kitaplar = []

    def kitap_odunc_al(self, kitap: Kitap):
        if kitap.mevcut:
            kitap.odunc_al()
            self.odunc_kitaplar.append(kitap)
            return f"{self.isim} '{kitap.baslik}' kitabını ödünç aldı."
        else:
            return f"Üzgünüz, '{kitap.baslik}' kitabı şu anda mevcut değil."

    def kitap_iade_et(self, kitap: Kitap):
        if kitap in self.odunc_kitaplar:
            kitap.iade_et()
            self.odunc_kitaplar.remove(kitap)
            return f"{self.isim} '{kitap.baslik}' kitabını iade etti."
        else:
            return f"{self.isim} '{kitap.baslik}' kitabını ödünç almamış."

    def bilgi(self):
        kitap_listesi = ', '.join([kitap.baslik for kitap in self.odunc_kitaplar]) if self.odunc_kitaplar else 'Hiç kitap ödünç alınmamış.'
        return f"Üye: {self.isim}, No: {self.uye_no}, Kitaplar: {kitap_listesi}"


class Kutuphane:
    def __init__(self, ad):
        self.ad = ad
        self.kitaplar = []
        self.uyeler = []

    def kitap_ekle(self, kitap: Kitap):
        self.kitaplar.append(kitap)
        return f"'{kitap.baslik}' kütüphaneye eklendi."

    def uye_ekle(self, uye: Uye):
        self.uyeler.append(uye)
        return f"{uye.isim} kütüphaneye eklendi."

    def kitaplari_listele(self):
        print(f"\n--- {self.ad} Kitapları ---")
        for k in self.kitaplar:
            print(k.bilgi())

    def uyeleri_listele(self):
        print(f"\n--- {self.ad} Üyeleri ---")
        for u in self.uyeler:
            print(u.bilgi())
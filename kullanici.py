from sepet import Sepet


class Kullanici:
    def __init__(self, ad, eposta):
        self.ad = ad
        self.eposta = eposta

    def bilgileri_goster(self):
        print("Ad: " + self.ad + " - E-posta: " + self.eposta)


class Musteri(Kullanici):
    def __init__(self, ad, eposta):
        Kullanici.__init__(self, ad, eposta)
        self.sepet = Sepet()

    def sepete_urun_ekle(self, urun):
        if urun.stok_al() > 0:
            self.sepet.urun_ekle(urun)
            urun.stok_azalt()
            print(urun.urun_adi + " sepete eklendi.")
        else:
            print(urun.urun_adi + " stokta yok.")

    def sepeti_goster(self):
        self.sepet.sepeti_goster()

    def alisverisi_tamamla(self):
        if len(self.sepet.urunler) == 0:
            print("Sepetiniz bos, alisveris tamamlanamadi.")
        else:
            toplam = self.sepet.toplam_tutar()
            print("Alisveris tamamlandi! Toplam tutar: " + str(toplam) + " TL")
            self.sepet.urunler = []

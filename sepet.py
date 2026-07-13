class Sepet:
    def __init__(self):
        self.urunler = []

    def urun_ekle(self, urun):
        self.urunler.append(urun)

    def sepeti_goster(self):
        if len(self.urunler) == 0:
            print("Sepetiniz bos.")
        else:
            print("--- Sepetiniz ---")
            for urun in self.urunler:
                urun.bilgileri_goster()
            print("Toplam: " + str(self.toplam_tutar()) + " TL")

    def toplam_tutar(self):
        toplam = 0
        for urun in self.urunler:
            toplam = toplam + urun.fiyat_al()
        return toplam

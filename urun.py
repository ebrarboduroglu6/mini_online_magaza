class Urun:
    def __init__(self, urun_adi, fiyat, stok):
        self.urun_adi = urun_adi
        self.__fiyat = fiyat
        self.__stok = stok

    def bilgileri_goster(self):
        print(self.urun_adi + " - Fiyat: " + str(self.__fiyat) + " TL - Stok: " + str(self.__stok))

    def fiyat_al(self):
        return self.__fiyat

    def stok_al(self):
        return self.__stok

    def stok_azalt(self):
        if self.__stok > 0:
            self.__stok = self.__stok - 1

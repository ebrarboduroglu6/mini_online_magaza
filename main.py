from urun import Urun
from kullanici import Musteri


def urunleri_olustur():
    urunler = []
    urunler.append(Urun("Telefon", 15000, 5))
    urunler.append(Urun("Kulaklik", 500, 10))
    urunler.append(Urun("Klavye", 800, 8))
    urunler.append(Urun("Mouse", 300, 15))
    return urunler


def urunleri_listele(urunler):
    print("\n--- Urun Listesi ---")
    for i in range(len(urunler)):
        print(str(i + 1) + ". ", end="")
        urunler[i].bilgileri_goster()


def urun_sec(urunler):
    urunleri_listele(urunler)
    secim = input("Urun numarasini girin: ")
    numara = int(secim)
    if numara >= 1 and numara <= len(urunler):
        return urunler[numara - 1]
    else:
        print("Gecersiz urun numarasi.")
        return None


def menu_goster():
    print("\n--- Mini Online Magaza ---")
    print("1. Urunleri Listele")
    print("2. Sepete Urun Ekle")
    print("3. Sepeti Goster")
    print("4. Alisverisi Tamamla")
    print("5. Cikis")


def main():
    urunler = urunleri_olustur()

    print("Hos geldiniz!")
    ad = input("Adinizi girin: ")
    eposta = input("E-posta adresinizi girin: ")
    musteri = Musteri(ad, eposta)
    musteri.bilgileri_goster()

    devam = True
    while devam:
        menu_goster()
        secim = input("Seciminiz: ")

        if secim == "1":
            urunleri_listele(urunler)
        elif secim == "2":
            urun = urun_sec(urunler)
            if urun != None:
                musteri.sepete_urun_ekle(urun)
        elif secim == "3":
            musteri.sepeti_goster()
        elif secim == "4":
            musteri.alisverisi_tamamla()
        elif secim == "5":
            print("Cikis yapiliyor. Iyi gunler!")
            devam = False
        else:
            print("Gecersiz secim, tekrar deneyin.")


main()

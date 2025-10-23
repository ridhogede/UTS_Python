def hitung_ongkir(berat_kg, kota, asuransi=False):
    tarif_dasar = {
        "Jakarta": 10000,
        "Surakarta": 8000,
        "Bandung": 12000,
        "Yogyakarta": 9000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia"

    ongkir = tarif_dasar[kota] + 2000 * berat_kg
    if asuransi:
        ongkir += 3000
    return ongkir


print(hitung_ongkir(2, "Surakarta"))
print(hitung_ongkir(5, "Jakarta", True))
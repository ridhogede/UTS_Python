jadwal = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]

cari = input("Masukkan hari yang ingin dicek: ")

if cari in jadwal:
    print(f"{cari} ada dalam jadwal kuliah.")
else:
    print(f"{cari} tidak ditemukan dalam jadwal kuliah.")

# ======================================================
# Program Kasir Sederhana
# Nama  : (isi namamu)
# Kelas : TI23A5
# ======================================================

print("=== Program Kasir Sederhana ===")

# Input data barang
nama_barang = input("Masukkan nama barang: ")
harga_barang = int(input("Masukkan harga barang (Rp): "))
jumlah = int(input("Masukkan jumlah barang: "))

# Hitung total belanja
total = harga_barang * jumlah
print(f"\nTotal yang harus dibayar: Rp{total:,}")

# Input pembayaran
bayar = int(input("Masukkan uang pembayaran (Rp): "))

# Hitung kembalian
if bayar < total:
    print("Uang tidak cukup! Transaksi dibatalkan.")
else:
    kembalian = bayar - total
    print(f"Kembalian: Rp{kembalian:,}")

print("\nTerima kasih telah berbelanja di Toko Ridho!")

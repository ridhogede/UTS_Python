setoran1 = int(input("Masukkan setoran 1: "))
setoran2 = int(input("Masukkan setoran 2: "))
setoran3 = int(input("Masukkan setoran 3: "))

total = setoran1 + setoran2 + setoran3
print(f"Total setoran: {total}")

if total < 300000:
    print("Klasifikasi: Rendah")
elif 300000 <= total < 600000:
    print("Klasifikasi: Sedang")
elif total >= 600000:
    print("Klasifikasi: Tinggi")
else:
    print("Input tidak valid")

def jadwal_hari(hari):
    jadwal = {
        "Senin": "Pemrograman Python",
        "Selasa": "Struktur Data",
        "Rabu": "Jaringan Komputer",
        "Kamis": "Sistem Terdistribusi",
        "Jumat": "Rekayasa Perangkat Lunak"
    }

    if hari in jadwal:
        return f"Jadwal hari {hari}: {jadwal[hari]}"
    else:
        return "Hari tidak ditemukan"


print(jadwal_hari("Senin"))
print(jadwal_hari("Minggu"))
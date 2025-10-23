from pathlib import Path
import csv
import json
import logging

# Setup logging
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

try:
    # 1. Membuat folder data
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    csv_path = data_dir / "presensi.csv"
    json_path = data_dir / "ringkasan.json"

    # 2. Menulis file CSV
    data_csv = [
        ["nim", "nama", "hadir_uts"],
        ["23001", "Ridho", 1],
        ["23002", "Dita", 0],
        ["23003", "Bayu", 1]
    ]

    with csv_path.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data_csv)

    logging.info("File CSV berhasil dibuat")

    # 3. Membaca kembali CSV dan hitung total hadir
    with csv_path.open("r") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    total = len(data)
    hadir = sum(int(row["hadir_uts"]) for row in data)
    persen = (hadir / total) * 100

    hasil = {
        "total_mahasiswa": total,
        "hadir": hadir,
        "persentase_hadir": f"{persen:.2f}%"
    }

    # 4. Menyimpan ke JSON
    with json_path.open("w") as file_json:
        json.dump(hasil, file_json, indent=4)

    logging.info("Data berhasil disimpan ke JSON")

except Exception as e:
    logging
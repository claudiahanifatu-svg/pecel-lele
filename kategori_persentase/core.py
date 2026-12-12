import json
import os

FILE = "data/kategori_persentase.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


daftar_persentase = muat_data()


def tampilkan_semua():
    return daftar_persentase


def tambah_persentase(nama, nilai):
    if not nama.strip():
        return False, "Nama kategori tidak boleh kosong."

    if nilai < 0 or nilai > 100:
        return False, "Persentase harus antara 0 sampai 100."

    id_baru = str(max(
        [int(i) for i in daftar_persentase],
        default=0
    ) + 1)

    daftar_persentase[id_baru] = {
        "nama": nama.strip(),
        "persentase": nilai
    }

    simpan_data(daftar_persentase)
    return True, "Kategori persentase berhasil ditambahkan."


def ubah_persentase(id_data, nama, nilai):
    if id_data not in daftar_persentase:
        return False, "Data tidak ditemukan."

    if not nama.strip() or nilai < 0 or nilai > 100:
        return False, "Data persentase tidak valid."

    daftar_persentase[id_data] = {
        "nama": nama.strip(),
        "persentase": nilai
    }

    simpan_data(daftar_persentase)
    return True, "Kategori persentase berhasil diubah."


def hapus_persentase(id_data):
    if id_data not in daftar_persentase:
        return False, "Data tidak ditemukan."

    del daftar_persentase[id_data]
    simpan_data(daftar_persentase)

    return True, "Kategori persentase berhasil dihapus."
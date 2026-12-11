import json
import os

FILE = "data/kategori_penyajian.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


daftar_penyajian = muat_data()


def tampilkan_semua():
    return daftar_penyajian


def tambah_penyajian(nama):
    if not nama.strip():
        return False, "Nama penyajian tidak boleh kosong."

    id_baru = str(max(
        [int(i) for i in daftar_penyajian],
        default=0
    ) + 1)

    daftar_penyajian[id_baru] = {
        "nama_penyajian": nama.strip()
    }

    simpan_data(daftar_penyajian)
    return True, "Kategori penyajian berhasil ditambahkan."


def ubah_penyajian(id_data, nama):
    if id_data not in daftar_penyajian:
        return False, "Data tidak ditemukan."

    if not nama.strip():
        return False, "Nama penyajian tidak boleh kosong."

    daftar_penyajian[id_data]["nama_penyajian"] = nama.strip()

    simpan_data(daftar_penyajian)
    return True, "Kategori penyajian berhasil diubah."


def hapus_penyajian(id_data):
    if id_data not in daftar_penyajian:
        return False, "Data tidak ditemukan."

    del daftar_penyajian[id_data]
    simpan_data(daftar_penyajian)

    return True, "Kategori penyajian berhasil dihapus."

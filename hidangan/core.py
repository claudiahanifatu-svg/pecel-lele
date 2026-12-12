import json
import os

FILE = "data/hidangan.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


daftar_hidangan = muat_data()


def tampilkan_semua():
    return daftar_hidangan


def tambah_hidangan(nama, harga, kategori):
    if not nama.strip():
        return False, "Nama hidangan tidak boleh kosong."

    if harga <= 0:
        return False, "Harga harus lebih dari nol."

    id_baru = str(max([int(i) for i in daftar_hidangan], default=0) + 1)

    daftar_hidangan[id_baru] = {
        "nama": nama.strip(),
        "harga": harga,
        "kategori": kategori
    }

    simpan_data(daftar_hidangan)
    return True, "Hidangan berhasil ditambahkan."


def ubah_hidangan(id_hidangan, nama, harga, kategori):
    if id_hidangan not in daftar_hidangan:
        return False, "Hidangan tidak ditemukan."

    if not nama.strip() or harga <= 0:
        return False, "Data hidangan tidak valid."

    daftar_hidangan[id_hidangan] = {
        "nama": nama.strip(),
        "harga": harga,
        "kategori": kategori
    }

    simpan_data(daftar_hidangan)
    return True, "Hidangan berhasil diubah."


def hapus_hidangan(id_hidangan):
    if id_hidangan not in daftar_hidangan:
        return False, "Hidangan tidak ditemukan."

    del daftar_hidangan[id_hidangan]
    simpan_data(daftar_hidangan)

    return True, "Hidangan berhasil dihapus."
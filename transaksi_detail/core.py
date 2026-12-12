import json
import os

FILE = "data/transaksi_detail.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


daftar_detail = muat_data()


def tampilkan_semua():
    return daftar_detail


def tambah_detail(id_transaksi, nama_hidangan, jumlah, harga):
    if not id_transaksi.strip() or not nama_hidangan.strip():
        return False, "ID transaksi dan nama hidangan wajib diisi."

    if jumlah <= 0 or harga <= 0:
        return False, "Jumlah dan harga harus lebih dari nol."

    subtotal = jumlah * harga

    id_baru = str(max(
        [int(i) for i in daftar_detail],
        default=0
    ) + 1)

    daftar_detail[id_baru] = {
        "id_transaksi": id_transaksi,
        "nama_hidangan": nama_hidangan.strip(),
        "jumlah": jumlah,
        "harga": harga,
        "subtotal": subtotal
    }

    simpan_data(daftar_detail)

    return True, f"Detail berhasil ditambahkan. Subtotal: Rp{subtotal}"


def cari_detail(id_detail):
    if id_detail not in daftar_detail:
        return None

    return daftar_detail[id_detail]


def hapus_detail(id_detail):
    if id_detail not in daftar_detail:
        return False, "Detail transaksi tidak ditemukan."

    del daftar_detail[id_detail]
    simpan_data(daftar_detail)

    return True, "Detail transaksi berhasil dihapus."
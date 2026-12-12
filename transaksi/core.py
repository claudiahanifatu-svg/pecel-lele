import json
import os
from datetime import datetime

FILE = "data/transaksi.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


daftar_transaksi = muat_data()


def tampilkan_semua():
    return daftar_transaksi


def tambah_transaksi(nama_pelanggan, total, metode_pembayaran):
    if not nama_pelanggan.strip():
        return False, "Nama pelanggan tidak boleh kosong."

    if total <= 0:
        return False, "Total transaksi tidak valid."

    id_baru = str(max([int(i) for i in daftar_transaksi], default=0) + 1)

    daftar_transaksi[id_baru] = {
        "nama_pelanggan": nama_pelanggan.strip(),
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total": total,
        "metode_pembayaran": metode_pembayaran
    }

    simpan_data(daftar_transaksi)
    return True, "Transaksi berhasil disimpan."


def hapus_transaksi(id_transaksi):
    if id_transaksi not in daftar_transaksi:
        return False, "Transaksi tidak ditemukan."

    del daftar_transaksi[id_transaksi]
    simpan_data(daftar_transaksi)

    return True, "Transaksi berhasil dihapus."
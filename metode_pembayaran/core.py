import json
import os

from data import daftar_transaksi


# Tipe data
tipe_rincian = dict[str, str | float]
tipe_metode = dict[int, tipe_rincian]


# Lokasi file JSON
FILE_JSON = "data/metode_pembayaran.json"


# Menyimpan data ke JSON
def simpan_data(data: tipe_metode) -> None:
    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)

    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Memuat data dari JSON
def muat_data() -> tipe_metode:
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_json = json.load(file)

    return {
        int(id_data): rincian
        for id_data, rincian in data_json.items()
    }


# Data metode pembayaran
daftar_metode_pembayaran: tipe_metode = muat_data()


# Mengambil semua data metode pembayaran
def ambil_semua_metode_pembayaran() -> tipe_metode:
    return daftar_metode_pembayaran


# Membuat ID baru
def buat_id_baru(data: tipe_metode) -> int:
    return max(data.keys(), default=0) + 1


# Mengecek apakah data masih digunakan transaksi
def sedang_dipakai(
    data_transaksi: dict,
    nama_kolom: str,
    id_data: int
) -> bool:

    for transaksi in data_transaksi.values():
        if isinstance(transaksi, dict):
            if transaksi.get(nama_kolom) == id_data:
                return True

    return False


# Menambahkan metode pembayaran
def tambah_metode_pembayaran(
    keterangan: str,
    beban_persen: float
) -> int:

    id_baru = buat_id_baru(daftar_metode_pembayaran)

    daftar_metode_pembayaran[id_baru] = {
        "keterangan": keterangan,
        "beban_persen": beban_persen
    }

    simpan_data(daftar_metode_pembayaran)

    return id_baru


# Mengubah metode pembayaran
def ubah_metode_pembayaran(
    id_data: int,
    keterangan: str,
    beban_persen: float
) -> None:

    if id_data not in daftar_metode_pembayaran:
        return

    daftar_metode_pembayaran[id_data] = {
        "keterangan": keterangan,
        "beban_persen": beban_persen
    }

    simpan_data(daftar_metode_pembayaran)


# Menghapus metode pembayaran
def hapus_metode_pembayaran(id_data: int) -> str:

    if id_data not in daftar_metode_pembayaran:
        return "tidak ditemukan"

    if sedang_dipakai(
        daftar_transaksi,
        "id_metode_pembayaran",
        id_data
    ):
        return "dipakai"

    del daftar_metode_pembayaran[id_data]

    simpan_data(daftar_metode_pembayaran)

    return "berhasil"
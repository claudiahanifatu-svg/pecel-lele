import json
import os

tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]

FILE_JSON = "data/kategori.json"


def simpan_data(data: tipe_kategori) -> None:
    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)

    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def muat_data() -> tipe_kategori:
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_json = json.load(file)

    return {
        int(id_kategori): rincian
        for id_kategori, rincian in data_json.items()
    }


daftar_kategori: tipe_kategori = muat_data()


def ambil_semua_kategori() -> tipe_kategori:
    return daftar_kategori


def cari_kategori_id(
    id_kategori: int
) -> tuple[tipe_rincian | None, str]:

    if id_kategori not in daftar_kategori:
        return None, "Kategori tidak ditemukan."

    return daftar_kategori[id_kategori], "Kategori ditemukan."


def cari_kategori_nama(
    nama: str
) -> tuple[tipe_kategori, str]:

    nama = nama.strip().lower()

    if not nama:
        return {}, "Nama kategori tidak boleh kosong."

    hasil = {
        id_kategori: rincian
        for id_kategori, rincian in daftar_kategori.items()
        if nama in rincian["tambah_kategori"].lower()
    }

    if not hasil:
        return {}, "Kategori tidak ditemukan."

    return hasil, "Kategori ditemukan."


def tambah_kategori(
    nama: str,
    is_hidangan: bool
) -> tuple[bool, str]:

    nama = nama.strip()

    if not nama:
        return False, "Nama kategori tidak boleh kosong."

    for rincian in daftar_kategori.values():
        if rincian["nama_kategori"].lower() == nama.lower():
            return False, "Nama kategori sudah tersedia."

    id_baru = max(daftar_kategori.keys(), default=0) + 1

    daftar_kategori[id_baru] = {
        "nama_kategori": nama,
        "is_hidangan": is_hidangan
    }

    simpan_data(daftar_kategori)

    return True, "Kategori berhasil ditambahkan."


def ubah_kategori(
    id_kategori: int,
    nama_baru: str,
    is_hidangan: bool
) -> tuple[bool, str]:

    if id_kategori not in daftar_kategori:
        return False, "Kategori tidak ditemukan."

    nama_baru = nama_baru.strip()

    if not nama_baru:
        return False, "Nama kategori tidak boleh kosong."

    for id_lain, rincian in daftar_kategori.items():
        if (
            id_lain != id_kategori
            and rincian["nama_kategori"].lower() == nama_baru.lower()
        ):
            return False, "Nama kategori sudah digunakan."

    daftar_kategori[id_kategori] = {
        "nama_kategori": nama_baru,
        "is_hidangan": is_hidangan
    }

    simpan_data(daftar_kategori)

    return True, "Kategori berhasil diubah."


def hapus_kategori(
    id_kategori: int
) -> tuple[bool, str]:

    if id_kategori not in daftar_kategori:
        return False, "Kategori tidak ditemukan."

    del daftar_kategori[id_kategori]

    simpan_data(daftar_kategori)

    return True, "Kategori berhasil dihapus."
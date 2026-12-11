import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str]
tipe_perhitungan = dict[int, tipe_rincian]

# Konstanta nama file JSON dan lokasinya
FILE_JSON: str = "data/kategori_perhitungan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_perhitungan) -> None:
    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)

    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_perhitungan:
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah = json.load(file)

    hasil: tipe_perhitungan = {}

    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]

    return hasil


# Variable yang berisi daftar kategori perhitungan
daftar_perhitungan: tipe_perhitungan = muat_data()


# Mengambil semua data kategori perhitungan
def ambil_semua_perhitungan() -> tipe_perhitungan:
    return daftar_perhitungan


# Mencari kategori berdasarkan ID
def cari_perhitungan_id(
    id_perhitungan: int
) -> tuple[tipe_rincian | None, str]:

    if id_perhitungan not in daftar_perhitungan:
        return None, f"Kategori perhitungan dengan ID {id_perhitungan} tidak ditemukan."

    return daftar_perhitungan[id_perhitungan], "Data ditemukan."


# Mencari kategori berdasarkan nama
def cari_perhitungan_nama(
    nama_perhitungan: str
) -> tuple[tipe_perhitungan, str]:

    hasil: tipe_perhitungan = {}

    kata_bersih: str = nama_perhitungan.strip().lower()

    if not kata_bersih:
        return {}, "Input tidak boleh kosong."

    for id in daftar_perhitungan:
        info = daftar_perhitungan[id]
        nama = str(info["nama_perhitungan"])

        if kata_bersih in nama.lower():
            hasil[id] = info

    if not hasil:
        return {}, f"Kategori perhitungan dengan nama {nama_perhitungan} tidak ditemukan."

    return hasil, "Data ditemukan."


# Menambahkan kategori perhitungan baru
def tambah_perhitungan(
    nama_perhitungan: str,
    keterangan: str
) -> tuple[bool, str]:

    nama_bersih = nama_perhitungan.strip()

    if not nama_bersih:
        return False, "Gagal Tambah: Nama kategori tidak boleh kosong."

    for info in daftar_perhitungan.values():
        nama_ada = str(info["nama_perhitungan"]).lower()

        if nama_ada == nama_bersih.lower():
            return False, f"Kategori {nama_bersih} sudah terdaftar."

    if not daftar_perhitungan:
        id_baru = 1
    else:
        id_baru = max(daftar_perhitungan.keys()) + 1

    daftar_perhitungan[id_baru] = {
        "nama_perhitungan": nama_bersih,
        "keterangan": keterangan.strip()
    }

    simpan_data(daftar_perhitungan)

    return True, f"Kategori {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah kategori perhitungan
def ubah_perhitungan(
    id_perhitungan: int,
    nama_baru: str,
    keterangan_baru: str
) -> tuple[bool, str]:

    if id_perhitungan not in daftar_perhitungan:
        return False, f"Kategori dengan ID {id_perhitungan} tidak ditemukan."

    nama_bersih = nama_baru.strip()

    if not nama_bersih:
        return False, "Nama kategori tidak boleh kosong."

    for id in daftar_perhitungan:
        if id != id_perhitungan:
            info = daftar_perhitungan[id]

            if str(info["nama_perhitungan"]).lower() == nama_bersih.lower():
                return False, f"Nama {nama_bersih} sudah digunakan."

    daftar_perhitungan[id_perhitungan] = {
        "nama_perhitungan": nama_bersih,
        "keterangan": keterangan_baru.strip()
    }

    simpan_data(daftar_perhitungan)

    return True, f"Kategori dengan ID {id_perhitungan} berhasil diperbarui."


# Menghapus kategori perhitungan
def hapus_perhitungan(id_perhitungan: int) -> tuple[bool, str]:

    if id_perhitungan not in daftar_perhitungan:
        return False, f"Kategori dengan ID {id_perhitungan} tidak ditemukan."

    nama_terhapus = daftar_perhitungan[id_perhitungan]["nama_perhitungan"]

    del daftar_perhitungan[id_perhitungan]

    simpan_data(daftar_perhitungan)

    return True, f"Kategori {nama_terhapus} berhasil dihapus."
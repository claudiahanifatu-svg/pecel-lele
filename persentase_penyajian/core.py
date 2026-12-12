import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | float]
tipe_persentase = dict[int, tipe_rincian]

# Konstanta nama file JSON dan lokasinya
FILE_JSON: str = "data/persentase_penyajian.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_persentase) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)

    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke JSON
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_persentase:

    # Jika file JSON tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file JSON
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi JSON ke dictionary
        data_mentah = json.load(file)

    hasil: tipe_persentase = {}

    # Konversi key dari JSON yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]

    return hasil


# Variable yang berisi daftar persentase penyajian
daftar_persentase: tipe_persentase = muat_data()


# Mengambil semua data persentase penyajian
def ambil_semua_persentase() -> tipe_persentase:
    return daftar_persentase


# Mencari persentase penyajian berdasarkan ID
def cari_persentase_id(
    id_persentase: int
) -> tuple[tipe_rincian | None, str]:

    if id_persentase not in daftar_persentase:
        return None, f"Persentase dengan ID {id_persentase} tidak ditemukan."

    else:
        return daftar_persentase[id_persentase], "Data ditemukan."


# Mencari persentase penyajian berdasarkan nama
def cari_persentase_nama(
    nama_penyajian: str
) -> tuple[tipe_persentase, str]:

    hasil: tipe_persentase = {}

    # Menghilangkan spasi di awal dan akhir teks
    kata_bersih: str = nama_penyajian.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Input nama penyajian tidak boleh kosong."

    # Pencarian berdasarkan nama penyajian
    for id in daftar_persentase:
        info: tipe_rincian = daftar_persentase[id]

        nama: str = str(info["nama_penyajian"])

        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian
    if not hasil:
        return {}, f"Persentase penyajian {nama_penyajian} tidak ditemukan."

    else:
        return hasil, "Data ditemukan."


# Menambahkan persentase penyajian baru
def tambah_persentase(
    nama_penyajian: str,
    persentase: float
) -> tuple[bool, str]:

    nama_bersih: str = nama_penyajian.strip()

    # Validasi 1: Nama penyajian tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Tambah: Nama penyajian tidak boleh kosong."

    # Validasi 2: Persentase harus antara 0 sampai 100
    if persentase < 0 or persentase > 100:
        return False, "Gagal Tambah: Persentase harus antara 0 sampai 100."

    # Validasi 3: Nama penyajian tidak boleh sama
    for info in daftar_persentase.values():
        nama_ada: str = str(info["nama_penyajian"]).lower()

        if nama_ada == nama_bersih.lower():
            return False, f"Gagal Tambah: {nama_bersih} sudah terdaftar."

    # Pemberian ID secara otomatis
    if not daftar_persentase:
        id_baru: int = 1

    else:
        id_terbesar: int = max(daftar_persentase.keys())
        id_baru: int = id_terbesar + 1

    # Menambahkan data persentase baru
    daftar_persentase[id_baru] = {
        "nama_penyajian": nama_bersih,
        "persentase": persentase
    }

    # Memperbarui file JSON
    simpan_data(daftar_persentase)

    return True, (
        f"Persentase penyajian {nama_bersih} "
        f"berhasil ditambahkan dengan ID {id_baru}."
    )


# Mengubah data persentase penyajian
def ubah_persentase(
    id_persentase: int,
    nama_baru: str,
    persentase_baru: float
) -> tuple[bool, str]:

    # Validasi 1: ID harus tersedia
    if id_persentase not in daftar_persentase:
        return False, f"Gagal Ubah: ID {id_persentase} tidak ditemukan."

    nama_bersih: str = nama_baru.strip()

    # Validasi 2: Nama tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Ubah: Nama penyajian tidak boleh kosong."

    # Validasi 3: Persentase harus antara 0 sampai 100
    if persentase_baru < 0 or persentase_baru > 100:
        return False, "Gagal Ubah: Persentase harus antara 0 sampai 100."

    # Validasi 4: Nama tidak boleh sama dengan data lain
    for id in daftar_persentase:
        if id != id_persentase:
            info: tipe_rincian = daftar_persentase[id]

            nama_ada: str = str(info["nama_penyajian"]).lower()

            if nama_ada == nama_bersih.lower():
                return False, f"Gagal Ubah: Nama {nama_bersih} sudah digunakan."

    # Menyimpan perubahan data
    daftar_persentase[id_persentase]["nama_penyajian"] = nama_bersih
    daftar_persentase[id_persentase]["persentase"] = persentase_baru

    # Memperbarui file JSON
    simpan_data(daftar_persentase)

    return True, f"Data persentase ID {id_persentase} berhasil diperbarui."


# Menghapus data persentase penyajian
def hapus_persentase(id_persentase: int) -> tuple[bool, str]:

    # Validasi: ID harus tersedia
    if id_persentase not in daftar_persentase:
        return False, f"Gagal Hapus: ID {id_persentase} tidak ditemukan."

    # Mengambil nama data yang akan dihapus
    nama_terhapus: str = str(
        daftar_persentase[id_persentase]["nama_penyajian"]
    )

    # Menghapus data menggunakan keyword del
    del daftar_persentase[id_persentase]

    # Memperbarui file JSON
    simpan_data(daftar_persentase)

    return True, f"Persentase penyajian {nama_terhapus} berhasil dihapus."
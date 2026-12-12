import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str]
tipe_user = dict[int, tipe_rincian]

# Konstanta nama file JSON dan lokasinya
FILE_JSON: str = "data/user.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_user) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)

    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_user:

    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah = json.load(file)

    hasil: tipe_user = {}

    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]

    return hasil


# Variable yang berisi daftar user
daftar_user: tipe_user = muat_data()


# Mengambil semua data user
def ambil_semua_user() -> tipe_user:
    return daftar_user


# Mencari user berdasarkan ID
def cari_user_id(id_user: int) -> tuple[tipe_rincian | None, str]:

    if id_user not in daftar_user:
        return None, f"User dengan ID {id_user} tidak ditemukan."

    return daftar_user[id_user], "Data ditemukan."


# Mencari user berdasarkan nama
def cari_user_nama(nama_user: str) -> tuple[tipe_user, str]:

    hasil: tipe_user = {}

    kata_bersih: str = nama_user.strip().lower()

    if not kata_bersih:
        return {}, "Input nama tidak boleh kosong."

    for id in daftar_user:
        info = daftar_user[id]

        nama: str = info["nama"]

        if kata_bersih in nama.lower():
            hasil[id] = info

    if not hasil:
        return {}, f"User dengan nama {nama_user} tidak ditemukan."

    return hasil, "Data ditemukan."


# Menambahkan user baru
def tambah_user(
    nama: str,
    username: str,
    role: str
) -> tuple[bool, str]:

    nama_bersih: str = nama.strip()
    username_bersih: str = username.strip()
    role_bersih: str = role.strip()

    # Validasi nama
    if not nama_bersih:
        return False, "Gagal Tambah: Nama tidak boleh kosong."

    # Validasi username
    if not username_bersih:
        return False, "Gagal Tambah: Username tidak boleh kosong."

    # Validasi role
    if not role_bersih:
        return False, "Gagal Tambah: Role tidak boleh kosong."

    # Memeriksa username agar tidak sama
    for info in daftar_user.values():
        username_ada: str = info["username"].lower()

        if username_ada == username_bersih.lower():
            return False, "Gagal Tambah: Username sudah digunakan."

    # Membuat ID secara otomatis
    if not daftar_user:
        id_baru: int = 1
    else:
        id_terbesar: int = max(daftar_user.keys())
        id_baru: int = id_terbesar + 1

    # Menambahkan data user
    daftar_user[id_baru] = {
        "nama": nama_bersih,
        "username": username_bersih,
        "role": role_bersih
    }

    simpan_data(daftar_user)

    return True, f"User {nama_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data user
def ubah_user(
    id_user: int,
    nama_baru: str,
    username_baru: str,
    role_baru: str
) -> tuple[bool, str]:

    # Validasi ID
    if id_user not in daftar_user:
        return False, f"Gagal Ubah: User dengan ID {id_user} tidak ditemukan."

    nama_bersih: str = nama_baru.strip()
    username_bersih: str = username_baru.strip()
    role_bersih: str = role_baru.strip()

    # Validasi nama
    if not nama_bersih:
        return False, "Gagal Ubah: Nama tidak boleh kosong."

    # Validasi username
    if not username_bersih:
        return False, "Gagal Ubah: Username tidak boleh kosong."

    # Validasi role
    if not role_bersih:
        return False, "Gagal Ubah: Role tidak boleh kosong."

    # Memeriksa username yang sudah digunakan
    for id in daftar_user:
        if id != id_user:
            info = daftar_user[id]

            if info["username"].lower() == username_bersih.lower():
                return False, f"Gagal Ubah: Username sudah digunakan."

    # Menyimpan perubahan data
    daftar_user[id_user] = {
        "nama": nama_bersih,
        "username": username_bersih,
        "role": role_bersih
    }

    simpan_data(daftar_user)

    return True, f"User dengan ID {id_user} berhasil diperbarui."


# Menghapus data user
def hapus_user(id_user: int) -> tuple[bool, str]:

    if id_user not in daftar_user:
        return False, f"Gagal Hapus: User dengan ID {id_user} tidak ditemukan."

    nama_terhapus: str = daftar_user[id_user]["nama"]

    del daftar_user[id_user]

    simpan_data(daftar_user)

    return True, f"User {nama_terhapus} berhasil dihapus."
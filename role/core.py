import json
import os

FILE = "data/role.json"


def muat_data():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def simpan_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


daftar_role = muat_data()


def tampilkan_semua():
    return daftar_role


def tambah_role(nama):
    nama = nama.strip()

    if not nama:
        return False, "Nama role tidak boleh kosong."

    id_baru = str(max([int(i) for i in daftar_role], default=0) + 1)

    daftar_role[id_baru] = {"nama_role": nama}
    simpan_data(daftar_role)

    return True, "Role berhasil ditambahkan."


def ubah_role(id_role, nama):
    if id_role not in daftar_role:
        return False, "Role tidak ditemukan."

    if not nama.strip():
        return False, "Nama role tidak boleh kosong."

    daftar_role[id_role]["nama_role"] = nama.strip()
    simpan_data(daftar_role)

    return True, "Role berhasil diubah."


def hapus_role(id_role):
    if id_role not in daftar_role:
        return False, "Role tidak ditemukan."

    del daftar_role[id_role]
    simpan_data(daftar_role)

    return True, "Role berhasil dihapus."
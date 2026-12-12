import utils
from user import core


tipe_rincian = dict[str, str]
tipe_user = dict[int, tipe_rincian]


# Menampilkan daftar user
def tampilkan_daftar_user(data: tipe_user) -> None:

    print("\nDAFTAR USER:")
    print(f"{'ID':<5} | {'Nama':<20} | {'Username':<15} | {'Role':<10}")
    print("-" * 62)

    if not data:
        print("Data user masih kosong.")
        return

    for id in data:
        info = data[id]

        print(
            f"{id:<5} | "
            f"{info['nama']:<20} | "
            f"{info['username']:<15} | "
            f"{info['role']:<10}"
        )


# Menampilkan detail user
def tampilkan_detail_user(id_user: int, info: tipe_rincian) -> None:

    print(f"\nDETAIL USER ID {id_user}:")
    print(f"- Nama     : {info['nama']}")
    print(f"- Username : {info['username']}")
    print(f"- Role     : {info['role']}")


# Menu pengelolaan user
def tampilkan_menu_user() -> None:

    while True:
        print("\n=== MENU KELOLA USER ===")
        print("1. Tampilkan Semua User")
        print("2. Cari User berdasarkan ID")
        print("3. Cari User berdasarkan Nama")
        print("4. Tambah User")
        print("5. Ubah User")
        print("6. Hapus User")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua user
        if pilihan == "1":
            utils.bersihkan_layar()

            semua = core.ambil_semua_user()
            tampilkan_daftar_user(semua)

        # Cari user berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()

            tampilkan_daftar_user(core.ambil_semua_user())

            id_cari: int = utils.input_angka("\nMasukkan ID User: ")

            utils.bersihkan_layar()

            hasil, pesan = core.cari_user_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_user(id_cari, hasil)

        # Cari user berdasarkan nama
        elif pilihan == "3":
            utils.bersihkan_layar()

            tampilkan_daftar_user(core.ambil_semua_user())

            nama: str = input("\nMasukkan nama user yang dicari: ")

            utils.bersihkan_layar()

            hasil, pesan = core.cari_user_nama(nama)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_user(hasil)

        # Tambah user
        elif pilihan == "4":
            utils.bersihkan_layar()

            tampilkan_daftar_user(core.ambil_semua_user())

            nama: str = input("\nMasukkan nama user: ")
            username: str = input("Masukkan username: ")
            role: str = input("Masukkan role: ")

            utils.bersihkan_layar()

            sukses, pesan = core.tambah_user(
                nama, username, role
            )

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Ubah user
        elif pilihan == "5":
            utils.bersihkan_layar()

            tampilkan_daftar_user(core.ambil_semua_user())

            id_ubah: int = utils.input_angka(
                "\nMasukkan ID User yang ingin diubah: "
            )

            hasil_cek, pesan_cek = core.cari_user_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            nama_baru: str = input("Masukkan nama baru: ")
            username_baru: str = input("Masukkan username baru: ")
            role_baru: str = input("Masukkan role baru: ")

            utils.bersihkan_layar()

            sukses, pesan = core.ubah_user(
                id_ubah,
                nama_baru,
                username_baru,
                role_baru
            )

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Hapus user
        elif pilihan == "6":
            utils.bersihkan_layar()

            tampilkan_daftar_user(core.ambil_semua_user())

            id_hapus: int = utils.input_angka(
                "\nMasukkan ID User yang ingin dihapus: "
            )

            utils.bersihkan_layar()

            sukses, pesan = core.hapus_user(id_hapus)

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
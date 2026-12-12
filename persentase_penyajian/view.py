import utils
from persentase_penyajian import core


tipe_rincian = dict[str, str | float]
tipe_persentase = dict[int, tipe_rincian]


# Menampilkan daftar persentase penyajian
def tampilkan_daftar_persentase(data: tipe_persentase) -> None:

    print("\nDAFTAR PERSENTASE PENYAJIAN:")
    print(f"{'ID':<5} | {'Nama Penyajian':<25} | {'Persentase':^12}")
    print("-" * 50)

    if not data:
        print("Data persentase penyajian masih kosong.")
        return

    for id in data:
        info = data[id]

        print(
            f"{id:<5} | "
            f"{info['nama_penyajian']:<25} | "
            f"{info['persentase']:>10}%"
        )


# Menampilkan detail persentase penyajian
def tampilkan_detail_persentase(
    id_persentase: int,
    info: tipe_rincian
) -> None:

    print(f"\nDETAIL PERSENTASE PENYAJIAN ID {id_persentase}:")
    print(f"- Nama Penyajian : {info['nama_penyajian']}")
    print(f"- Persentase     : {info['persentase']}%")


# Mengambil input angka desimal
def input_persentase(pesan: str) -> float:

    while True:
        try:
            return float(input(pesan))

        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")


# Menampilkan menu persentase penyajian
def tampilkan_menu_persentase() -> None:

    while True:
        print("\n=== MENU KELOLA PERSENTASE PENYAJIAN ===")
        print("1. Tampilkan Semua Persentase")
        print("2. Cari Persentase berdasarkan ID")
        print("3. Cari Persentase berdasarkan Nama")
        print("4. Tambah Persentase")
        print("5. Ubah Persentase")
        print("6. Hapus Persentase")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua persentase
        if pilihan == "1":
            utils.bersihkan_layar()

            semua = core.ambil_semua_persentase()
            tampilkan_daftar_persentase(semua)

        # Cari berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()

            tampilkan_daftar_persentase(
                core.ambil_semua_persentase()
            )

            id_cari: int = utils.input_angka(
                "\nMasukkan ID Persentase: "
            )

            utils.bersihkan_layar()

            hasil, pesan = core.cari_persentase_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")

            else:
                tampilkan_detail_persentase(id_cari, hasil)

        # Cari berdasarkan nama
        elif pilihan == "3":
            utils.bersihkan_layar()

            tampilkan_daftar_persentase(
                core.ambil_semua_persentase()
            )

            nama: str = input(
                "\nMasukkan nama penyajian yang dicari: "
            )

            utils.bersihkan_layar()

            hasil, pesan = core.cari_persentase_nama(nama)

            if not hasil:
                print(f"\n{pesan}")

            else:
                tampilkan_daftar_persentase(hasil)

        # Tambah persentase
        elif pilihan == "4":
            utils.bersihkan_layar()

            tampilkan_daftar_persentase(
                core.ambil_semua_persentase()
            )

            nama: str = input(
                "\nMasukkan nama penyajian: "
            )

            persentase: float = input_persentase(
                "Masukkan persentase (%): "
            )

            utils.bersihkan_layar()

            sukses, pesan = core.tambah_persentase(
                nama, persentase
            )

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(
                    core.ambil_semua_persentase()
                )

        # Ubah persentase
        elif pilihan == "5":
            utils.bersihkan_layar()

            tampilkan_daftar_persentase(
                core.ambil_semua_persentase()
            )

            id_ubah: int = utils.input_angka(
                "\nMasukkan ID Persentase yang ingin diubah: "
            )

            hasil_cek, pesan_cek = core.cari_persentase_id(
                id_ubah
            )

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            nama_baru: str = input(
                "Masukkan nama penyajian baru: "
            )

            persentase_baru: float = input_persentase(
                "Masukkan persentase baru (%): "
            )

            utils.bersihkan_layar()

            sukses, pesan = core.ubah_persentase(
                id_ubah,
                nama_baru,
                persentase_baru
            )

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(
                    core.ambil_semua_persentase()
                )

        # Hapus persentase
        elif pilihan == "6":
            utils.bersihkan_layar()

            tampilkan_daftar_persentase(
                core.ambil_semua_persentase()
            )

            id_hapus: int = utils.input_angka(
                "\nMasukkan ID Persentase yang ingin dihapus: "
            )

            utils.bersihkan_layar()

            sukses, pesan = core.hapus_persentase(id_hapus)

            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(
                    core.ambil_semua_persentase()
                )

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Pilihan tidak valid
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
from kategori_hidangan import core
from kategori_hidangan._init_ import (
    bersihkan_layar,
    input_angka,
    input_ya_tidak,
)

tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]


def tampilkan_daftar_kategori(data: tipe_kategori) -> None:
    print("\nDAFTAR KATEGORI HIDANGAN")
    print("-" * 55)
    print(f"{'ID':<10}{'Nama Kategori':<30}{'Hidangan?'}")
    print("-" * 55)

    if not data:
        print("Belum ada kategori.")
        return

    for id_kategori, rincian in data.items():
        status = "Ya" if rincian["is_hidangan"] else "Tidak"

        print(
            f"{id_kategori:<10}"
            f"{rincian['nama_kategori']:<30}"
            f"{status}"
        )


def tampilkan_detail_kategori(
    id_kategori: int,
    info: tipe_rincian
) -> None:

    print("\nDETAIL KATEGORI")
    print("-" * 30)
    print(f"ID Kategori   : {id_kategori}")
    print(f"Nama Kategori : {info['nama_kategori']}")
    print(
        f"Hidangan?     : "
        f"{'Ya' if info['is_hidangan'] else 'Tidak'}"
    )


def tampilkan_menu_kategori() -> None:
    while True:
        print("\n================================")
        print("      MENU KATEGORI HIDANGAN")
        print("================================")
        print("1. Tampilkan Semua Kategori")
        print("2. Cari Kategori Berdasarkan ID")
        print("3. Cari Kategori Berdasarkan Nama")
        print("4. Tambah Kategori")
        print("5. Ubah Kategori")
        print("6. Hapus Kategori")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            bersihkan_layar()
            tampilkan_daftar_kategori(
                core.ambil_semua_kategori()
            )

        elif pilihan == "2":
            id_kategori = input_angka("Masukkan ID: ")
            data, pesan = core.cari_kategori_id(id_kategori)
            print(pesan)

            if data:
                tampilkan_detail_kategori(id_kategori, data)

        elif pilihan == "3":
            nama = input("Masukkan nama kategori: ")
            data, pesan = core.cari_kategori_nama(nama)
            print(pesan)

            if data:
                tampilkan_daftar_kategori(data)

        elif pilihan == "4":
            nama = input("Nama kategori: ")
            is_hidangan = input_ya_tidak(
                "Apakah termasuk hidangan? (y/n): "
            )

            _, pesan = core.tambah_kategori(
                nama, is_hidangan
            )
            print(pesan)

        elif pilihan == "5":
            id_kategori = input_angka(
                "Masukkan ID kategori: "
            )

            data, pesan = core.cari_kategori_id(id_kategori)
            print(pesan)

            if data:
                nama_baru = input("Nama kategori baru: ")
                is_hidangan = input_ya_tidak(
                    "Apakah termasuk hidangan? (y/n): "
                )

                _, pesan = core.ubah_kategori(
                    id_kategori, nama_baru, is_hidangan
                )
                print(pesan)

        elif pilihan == "6":
            id_kategori = input_angka(
                "Masukkan ID kategori yang dihapus: "
            )

            konfirmasi = input_ya_tidak(
                "Yakin ingin menghapus? (y/n): "
            )

            if konfirmasi:
                _, pesan = core.hapus_kategori(id_kategori)
                print(pesan)
            else:
                print("Penghapusan dibatalkan.")

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
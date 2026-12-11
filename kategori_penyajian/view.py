
from kategori_penyajian import core


def menu_kategori_penyajian() -> None:
    while True:
        print("\n=== MENU KATEGORI PENYAJIAN ===")
        print("1. Tampilkan Data")
        print("2. Tambah Data")
        print("3. Ubah Data")
        print("4. Hapus Data")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            for id_data, data in core.tampilkan_semua().items():
                print(id_data, data)

        elif pilihan == "2":
            nama = input("Nama penyajian: ")
            print(core.tambah_penyajian(nama)[1])

        elif pilihan == "3":
            id_data = input("ID penyajian: ")
            nama = input("Nama baru: ")
            print(core.ubah_penyajian(id_data, nama)[1])

        elif pilihan == "4":
            id_data = input("ID penyajian: ")
            print(core.hapus_penyajian(id_data)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")

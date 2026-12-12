from kategori_persentase import core


def tampilkan_menu():
    while True:
        print("\n=== KATEGORI PERSENTASE ===")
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
            nama = input("Nama kategori: ")
            nilai = float(input("Nilai persentase: "))
            print(core.tambah_persentase(nama, nilai)[1])

        elif pilihan == "3":
            id_data = input("ID kategori: ")
            nama = input("Nama baru: ")
            nilai = float(input("Persentase baru: "))
            print(
                core.ubah_persentase(
                    id_data, nama, nilai
                )[1]
            )

        elif pilihan == "4":
            id_data = input("ID kategori: ")
            print(core.hapus_persentase(id_data)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
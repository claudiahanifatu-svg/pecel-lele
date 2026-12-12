from hidangan import core


def menu_hidangan():
    while True:
        print("\n=== MENU HIDANGAN ===")
        print("1. Tampilkan Hidangan")
        print("2. Tambah Hidangan")
        print("3. Ubah Hidangan")
        print("4. Hapus Hidangan")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            for id_hidangan, data in core.tampilkan_semua().items():
                print(id_hidangan, data)

        elif pilihan == "2":
            nama = input("Nama hidangan: ")
            harga = int(input("Harga: "))
            kategori = input("Kategori: ")

            print(core.tambah_hidangan(nama, harga, kategori)[1])

        elif pilihan == "3":
            id_hidangan = input("ID hidangan: ")
            nama = input("Nama baru: ")
            harga = int(input("Harga baru: "))
            kategori = input("Kategori baru: ")

            print(
                core.ubah_hidangan(
                    id_hidangan, nama, harga, kategori
                )[1]
            )

        elif pilihan == "4":
            id_hidangan = input("ID hidangan: ")
            print(core.hapus_hidangan(id_hidangan)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
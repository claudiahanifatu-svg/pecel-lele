from role import core


def menu_role():
    while True:
        print("\n=== MENU ROLE ===")
        print("1. Tampilkan Role")
        print("2. Tambah Role")
        print("3. Ubah Role")
        print("4. Hapus Role")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            for id_role, data in core.tampilkan_semua().items():
                print(id_role, data)

        elif pilihan == "2":
            nama = input("Nama role: ")
            print(core.tambah_role(nama)[1])

        elif pilihan == "3":
            id_role = input("ID role: ")
            nama = input("Nama role baru: ")
            print(core.ubah_role(id_role, nama)[1])

        elif pilihan == "4":
            id_role = input("ID role: ")
            print(core.hapus_role(id_role)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
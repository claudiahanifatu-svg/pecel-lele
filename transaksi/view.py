from transaksi import core


def menu_transaksi():
    while True:
        print("\n=== MENU TRANSAKSI ===")
        print("1. Tampilkan Transaksi")
        print("2. Tambah Transaksi")
        print("3. Hapus Transaksi")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            for id_transaksi, data in core.tampilkan_semua().items():
                print(id_transaksi, data)

        elif pilihan == "2":
            nama = input("Nama pelanggan: ")
            total = int(input("Total pembayaran: Rp "))
            metode = input("Metode pembayaran: ")

            print(
                core.tambah_transaksi(nama, total, metode)[1]
            )

        elif pilihan == "3":
            id_transaksi = input("ID transaksi: ")
            print(core.hapus_transaksi(id_transaksi)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
from transaksi_detail import core


def tampilkan_menu():
    while True:
        print("\n=== TRANSAKSI DETAIL ===")
        print("1. Tampilkan Detail")
        print("2. Tambah Detail")
        print("3. Cari Detail")
        print("4. Hapus Detail")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            for id_detail, data in core.tampilkan_semua().items():
                print(id_detail, data)

        elif pilihan == "2":
            id_transaksi = input("ID transaksi: ")
            nama = input("Nama hidangan: ")
            jumlah = int(input("Jumlah: "))
            harga = int(input("Harga satuan: "))

            print(
                core.tambah_detail(
                    id_transaksi, nama, jumlah, harga
                )[1]
            )

        elif pilihan == "3":
            id_detail = input("ID detail: ")
            print(core.cari_detail(id_detail))

        elif pilihan == "4":
            id_detail = input("ID detail: ")
            print(core.hapus_detail(id_detail)[1])

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")
def submenu(judul: str, daftar_menu: dict) -> None:
    while True:
        print(f"\n{judul}")
        print("=" * 40)

        for nomor, (nama, fungsi) in daftar_menu.items():
            print(f"{nomor}. {nama}")

        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            return

        elif pilihan in daftar_menu:
            nama, fungsi = daftar_menu[pilihan]
            fungsi()

        else:
            print("Pilihan tidak valid!")
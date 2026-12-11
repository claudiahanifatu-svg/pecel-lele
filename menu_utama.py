from kategori_hidangan._init_ import bersihkan_layar, input_angka
from kategori_hidangan.view import tampilkan_menu_kategori
from kategori_perhitungan.view import menu_kategori_perhitungan


def tampilkan_menu_utama() -> None:
    while True:
        print("\n==============================")
        print("  APLIKASI KASIR PECEL LELE")
        print("==============================")
        print("1. Kategori Hidangan")
        print("2. Kategori Perhitungan")
        print("0. Keluar Program")

        pilihan = input_angka("Pilih menu: ")

        if pilihan == 1:
            bersihkan_layar()
            tampilkan_menu_kategori()
        elif pilihan == 2:
            menu_kategori_perhitungan()
        elif pilihan == 0:
            print("Terima kasih!")
            print("Program selesai.")
            break
        
        else:
            print("Pilihan tidak valid.")
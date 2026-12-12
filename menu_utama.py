from kategori_hidangan._init_ import bersihkan_layar, input_angka
from kategori_hidangan.view import tampilkan_menu_kategori
from kategori_perhitungan.view import menu_kategori_perhitungan
from kategori_penyajian.view import menu_kategori_penyajian
from role.view import menu_role
from metode_pembayaran. view import menu_metode_pembayaran
from hidangan.view import menu_hidangan
from kategori_persentase.view import tampilkan_menu as menu_kategori_persentase
from user.view import tampilkan_menu_user
from persentase_penyajian.view import tampilkan_menu_persentase
from transaksi.view import menu_transaksi
from transaksi_detail.view import tampilkan_menu as menu_transaksi_detail


def tampilkan_menu_utama() -> None:
    while True:
        print("\n==============================")
        print("  APLIKASI KASIR PECEL LELE")
        print("==============================")
        print("1. Kategori Hidangan")
        print("2. Kategori Perhitungan")
        print("3. Kategori Penyajian")
        print("4. Kategori Role")
        print("5. Kategori Metode Pembayaran")
        print("6. Kategori Hidangan")
        print("7. kategori persentase")
        print("8. User")
        print("9. Persentase Penyajian")
        print("10.Transaksi")
        print("11.Transaksi detail")
        print("0. Keluar Program")

        pilihan = input_angka("Pilih menu: ")

        if pilihan == 1:
            bersihkan_layar()
            tampilkan_menu_kategori()
        elif pilihan == 2:
            menu_kategori_perhitungan()
        elif pilihan == 3:
            menu_kategori_penyajian()
        elif pilihan == 4:
            menu_role()
        elif pilihan == 5:
            menu_metode_pembayaran()
        elif pilihan == 6:
            menu_hidangan()
        elif pilihan == 7:
            menu_kategori_persentase()
        elif pilihan == 8:
            tampilkan_menu_user()
        elif pilihan == 9:
            tampilkan_menu_persentase()
        elif pilihan ==10:
            menu_transaksi()
        elif pilihan == 11:
            menu_transaksi_detail()
        elif pilihan == 0:
            print("Terima kasih!")
            print("Program selesai.")
            break
        
        else:
            print("Pilihan tidak valid.")
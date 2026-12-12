from data import daftar_metode_pembayaran
from utils import (judul, tekan_enter, input_teks, input_angka, input_desimal,
                    input_ya_tidak, input_id_ada)
from .core import tambah_metode_pembayaran, ubah_metode_pembayaran, hapus_metode_pembayaran


def tampilkan_metode_pembayaran(data: dict[int, dict[str, str | float]]) -> None:
    print("\nDAFTAR METODE PEMBAYARAN:\n")
    print(f"{'ID':<3} | {'Metode':<20} | {'Beban%':<8}")
    print("-" * 37)
    if not data:
        print("Data metode pembayaran masih kosong.")
    else:
        for id_data, info in data.items():
            print(f"{id_data:<3} | {info['keterangan']:<20} | {info['beban_persen']:<8g}")


def form_tambah_metode_pembayaran() -> None:
    print("\n-- TAMBAH METODE PEMBAYARAN --")
    keterangan = input_teks("Nama metode          : ")
    beban_persen = input_desimal("Beban persen (0-100) : ", minimal=0, maksimal=100)
    id_baru = tambah_metode_pembayaran(keterangan, beban_persen)
    print(f"Berhasil! Data ditambahkan dengan ID {id_baru}.")


def form_ubah_metode_pembayaran() -> None:
    tampilkan_metode_pembayaran(daftar_metode_pembayaran)
    id_data = input_id_ada("\nID yang diubah (0 = batal): ", daftar_metode_pembayaran, boleh_batal=True)
    if id_data == 0:
        print("Perubahan dibatalkan.")
        return
    lama = daftar_metode_pembayaran[id_data]
    print("(Tekan Enter untuk mempertahankan isi lama)")
    keterangan = input_teks("Nama metode          : ", lama=lama["keterangan"])
    beban_persen = input_desimal("Beban persen (0-100) : ", minimal=0, maksimal=100, lama=lama["beban_persen"])
    ubah_metode_pembayaran(id_data, keterangan, beban_persen)
    print("Berhasil! Data sudah diperbarui.")


def form_hapus_metode_pembayaran() -> None:
    tampilkan_metode_pembayaran(daftar_metode_pembayaran)
    id_data = input_id_ada("\nID yang dihapus (0 = batal): ", daftar_metode_pembayaran, boleh_batal=True)
    if id_data == 0:
        print("Penghapusan dibatalkan.")
        return
    if not input_ya_tidak("Yakin ingin menghapus? (y/t): "):
        print("Penghapusan dibatalkan.")
        return
    hasil = hapus_metode_pembayaran(id_data)
    if hasil == "dipakai":
        print("Gagal! Data ini masih dipakai di data lain, tidak boleh dihapus.")
    else:
        print("Berhasil! Data sudah dihapus.")


def menu_metode_pembayaran() -> None:
    while True:
        judul("KELOLA METODE PEMBAYARAN")
        print("1. Lihat data")
        print("2. Tambah data")
        print("3. Ubah data")
        print("4. Hapus data")
        print("0. Kembali ke menu utama")
        pilihan = input_angka("Masukkan pilihan Anda: ")

        if pilihan == 1:
            tampilkan_metode_pembayaran(daftar_metode_pembayaran)
            tekan_enter()
        elif pilihan == 2:
            form_tambah_metode_pembayaran()
            tekan_enter()
        elif pilihan == 3:
            form_ubah_metode_pembayaran()
            tekan_enter()
        elif pilihan == 4:
            form_hapus_metode_pembayaran()
            tekan_enter()
        elif pilihan == 0:
            break
        else:
            print("Pilihan tidak tersedia.")
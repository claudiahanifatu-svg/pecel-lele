import utils


daftar_kategori_perhitungan : dict[ int, dict[str, str] ] = {
    1 : {
        "keterangan" : "Penambahan"
    },
    2 : {
        "keterangan" : "Pengurangan"
    },
}


def tampilkan_kategori_perhitungan() -> None:
    baris : list[list] = []
    for id_perhitungan, info in daftar_kategori_perhitungan.items():
        baris.append([id_perhitungan, info["keterangan"]])
    utils.cetak_tabel(
        "Daftar Kategori Perhitungan",
        [("ID", 3, "<"), ("Keterangan", 20, "<")],
        baris
    )


def tambah_kategori_perhitungan() -> None:
    print("\nTAMBAH KATEGORI PERHITUNGAN")
    keterangan : str = utils.input_teks("Keterangan : ")
    id_baru : int = utils.buat_id_baru(daftar_kategori_perhitungan)
    daftar_kategori_perhitungan[id_baru] = {"keterangan": keterangan}
    print(f"\nKategori perhitungan '{keterangan}' berhasil ditambahkan dengan ID {id_baru}.")


def ubah_kategori_perhitungan() -> None:
    tampilkan_kategori_perhitungan()
    id_perhitungan : int | None = utils.input_id("\nID yang diubah (0 = batal): ", daftar_kategori_perhitungan)
    if id_perhitungan is None:
        print("\nDibatalkan.")
        return
    data = daftar_kategori_perhitungan[id_perhitungan]
    print("(Tekan Enter jika tidak ingin mengubah isian)")
    data["keterangan"] = utils.input_teks(f"Keterangan [{data['keterangan']}]: ", default=data["keterangan"])
    print("\nKategori perhitungan berhasil diubah.")


def hapus_kategori_perhitungan() -> None:
    from kategori_persentase import daftar_kategori_persentase # type: ignore
    tampilkan_kategori_perhitungan()
    utils.hapus_dengan_cek(
        daftar_kategori_perhitungan, "kategori perhitungan",
        lambda i: daftar_kategori_perhitungan[i]["keterangan"],
        [("kategori persentase", daftar_kategori_persentase, "id_kategori_perhitungan")]
    )


def menu_kategori_perhitungan() -> None:
    utils.submenu("MENU KATEGORI PERHITUNGAN", {
        "1": ("Tampilkan kategori perhitungan", tampilkan_kategori_perhitungan),
        "2": ("Tambah kategori perhitungan", tambah_kategori_perhitungan),
        "3": ("Ubah kategori perhitungan", ubah_kategori_perhitungan),
        "4": ("Hapus kategori perhitungan", hapus_kategori_perhitungan),
    })
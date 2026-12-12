import os

def bersihkan_layar() -> None:
    os.system("cls" if os.name == "nt" else "clear")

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

def judul(teks: str) -> None:
    print(f"\n{'=' * 40}")
    print(teks.center(40))
    print("=" * 40)


def tekan_enter() -> None:
    input("\nTekan Enter untuk melanjutkan...")


def input_teks(prompt: str, lama: str = "") -> str:
    hasil = input(prompt).strip()
    return hasil if hasil else lama


def input_angka(prompt: str, minimal: int = 0,
                maksimal: int = 999999) -> int:
    while True:
        try:
            nilai = int(input(prompt))
            if minimal <= nilai <= maksimal:
                return nilai
            print("Angka di luar batas!")
        except ValueError:
            print("Masukkan angka yang benar!")


def input_desimal(prompt: str, minimal: float = 0,
                  maksimal: float = 100,
                  lama=None) -> float:
    while True:
        teks = input(prompt).strip()
        if teks == "" and lama is not None:
            return float(lama)
        try:
            nilai = float(teks)
            if minimal <= nilai <= maksimal:
                return nilai
            print("Nilai di luar batas!")
        except ValueError:
            print("Masukkan angka desimal yang benar!")


def input_ya_tidak(prompt: str) -> bool:
    while True:
        jawaban = input(prompt).strip().lower()
        if jawaban in ("y", "ya"):
            return True
        if jawaban in ("t", "tidak"):
            return False
        print("Masukkan y atau t!")


def input_id_ada(prompt: str, data: dict,
                 boleh_batal: bool = False) -> int:
    while True:
        try:
            nilai = int(input(prompt))
            if boleh_batal and nilai == 0:
                return 0
            if nilai in data:
                return nilai
            print("ID tidak ditemukan!")
        except ValueError:
            print("Masukkan ID berupa angka!")
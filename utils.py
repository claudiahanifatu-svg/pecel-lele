import subprocess


def bersihkan_layar() -> None:
    subprocess.run("clear")


def input_angka(pesan: str) -> int:
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input tidak valid! Harap masukkan angka.")


def input_ya_tidak(pesan: str) -> bool:
    while True:
        jawaban: str = input(pesan).strip().lower()

        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        else:
            print(
                "Input tidak valid! Harap ketik 'y' "
                "untuk Ya atau 'n' untuk Tidak."
            )
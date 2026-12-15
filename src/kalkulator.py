"""Modul kalkulator sederhana untuk praktikum Standarisasi Coding."""

import os


def fungsi_berantakan( a,b ):
    tidak_dipakai=1
    return a+b

def tambah(a: float, b: float) -> float:
    """Mengembalikan hasil penjumlahan a + b."""
    return a + b


def kurang(a: float, b: float) -> float:
    """Mengembalikan hasil pengurangan a - b."""
    return a - b


def kali(a: float, b: float) -> float:
    """Mengembalikan hasil perkalian a * b."""
    return a * b


def bagi(a: float, b: float) -> float:
    """Mengembalikan hasil pembagian a / b.

    Raises:
        ZeroDivisionError: jika pembagi (b) bernilai nol.
    """
    if b == 0:
        raise ZeroDivisionError("Pembagi tidak boleh nol.")
    return a / b


def main() -> None:
    """Menampilkan contoh penggunaan kalkulator."""
    print("=== Kalkulator Sederhana ===")
    print(f"10 + 5 = {tambah(10, 5)}")
    print(f"10 - 5 = {kurang(10, 5)}")
    print(f"10 * 5 = {kali(10, 5)}")
    print(f"10 / 5 = {bagi(10, 5)}")
    try:
        print(f"10 / 0 = {bagi(10, 0)}")
    except ZeroDivisionError as error:
        print(f"10 / 0 = Error: {error}")


if __name__ == "__main__":
    main()

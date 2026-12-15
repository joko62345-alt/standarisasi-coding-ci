"""Unit test untuk modul kalkulator."""

import pytest

from src.kalkulator import bagi, kali, kurang, main, tambah


def test_tambah():
    assert tambah(2, 3) == 5
    assert tambah(-1, 1) == 0
    assert tambah(0.5, 0.25) == 0.75


def test_kurang():
    assert kurang(5, 3) == 2
    assert kurang(3, 5) == -2
    assert kurang(0, 0) == 0


def test_kali():
    assert kali(4, 3) == 12
    assert kali(-2, 3) == -6
    assert kali(5, 0) == 0


def test_bagi():
    assert bagi(10, 2) == 5
    assert bagi(7, 2) == 3.5
    assert bagi(-9, 3) == -3


def test_bagi_dengan_nol():
    with pytest.raises(ZeroDivisionError, match="Pembagi tidak boleh nol"):
        bagi(10, 0)


def test_main_menampilkan_hasil(capsys):
    main()
    keluaran = capsys.readouterr().out
    assert "10 + 5 = 15" in keluaran
    assert "10 / 5 = 2.0" in keluaran
    assert "Error: Pembagi tidak boleh nol." in keluaran

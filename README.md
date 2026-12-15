# Standarisasi Coding CI: Kalkulator Python

Project praktikum Pertemuan 12 mata kuliah Standarisasi Coding dengan materi Automasi dan CI/CD.

- Nama: Joko Sutrisno
- NIM: E41250149
- Kelas: TIF A

## Deskripsi Project

Project ini adalah aplikasi kalkulator sederhana berbahasa Python. Aplikasi memiliki fungsi penjumlahan, pengurangan, perkalian, pembagian, dan pemeriksaan pembagian dengan nol. Kode dilengkapi pemeriksaan otomatis (linter, formatter, pre-commit, unit test, dan CI pipeline).

## Tujuan Project

1. Menerapkan automasi standarisasi coding.
2. Menjaga kualitas dan konsistensi kode dengan linter dan formatter.
3. Mencegah kode yang tidak sesuai standar masuk ke repository.
4. Mengukur code coverage dengan batas minimal 80%.
5. Menjalankan CI pipeline otomatis dengan GitHub Actions.
6. Melindungi branch utama dengan branch protection.

## Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman |
| Ruff | Linter |
| Black | Formatter |
| pre-commit | Pemeriksaan otomatis sebelum commit |
| pytest | Unit testing |
| pytest-cov | Pengukuran coverage |
| Git dan GitHub | Version control dan hosting repository |
| GitHub Actions | CI pipeline |

## Struktur Folder

```
standarisasi-coding-ci/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── __init__.py
│   └── kalkulator.py
├── tests/
│   └── test_kalkulator.py
├── .gitignore
├── .pre-commit-config.yaml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Cara Instalasi

1. Clone repository:

```powershell
git clone https://github.com/joko62345-alt/standarisasi-coding-ci.git
cd standarisasi-coding-ci
```

2. Buat dan aktifkan virtual environment (Windows PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instal dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Cara Menjalankan Aplikasi

```powershell
python -m src.kalkulator
```

## Cara Menjalankan Ruff

```powershell
ruff check .
```

Untuk memperbaiki otomatis masalah yang aman diperbaiki:

```powershell
ruff check . --fix
```

## Cara Menjalankan Black

Memeriksa format tanpa mengubah file:

```powershell
black --check .
```

Merapikan format otomatis:

```powershell
black .
```

## Cara Menjalankan Pre-commit

Aktifkan hook sekali saja:

```powershell
pre-commit install
```

Periksa seluruh file:

```powershell
pre-commit run --all-files
```

Setelah hook aktif, pemeriksaan berjalan otomatis setiap `git commit`.

## Cara Menjalankan Pytest

```powershell
pytest
```

## Cara Memeriksa Coverage

```powershell
pytest --cov=src --cov-report=term-missing
```

Memeriksa batas minimal 80%:

```powershell
pytest --cov=src --cov-fail-under=80
```

## CI/CD Pipeline

Pipeline didefinisikan pada `.github/workflows/ci.yml` dan berjalan otomatis pada GitHub Actions ketika:

- terjadi push ke branch mana pun, dan
- terdapat Pull Request menuju branch `main`.

Langkah pipeline:

1. Checkout repository.
2. Setup Python.
3. Instal dependencies dari `requirements.txt`.
4. Ruff lint (`ruff check .`).
5. Black format check (`black --check .`).
6. Pytest.
7. Coverage gate minimal 80%.

Job pipeline bernama **Lint, Test, dan Coverage**. Branch `main` dilindungi dengan branch protection: perubahan harus melalui Pull Request, dan check tersebut wajib berhasil sebelum merge.

## Coverage Gate Minimal 80%

Coverage gate adalah batas kualitas yang membuat pipeline **gagal** jika persentase kode yang diuji kurang dari 80%. Pengaturannya memakai opsi `--cov-fail-under=80` pada pytest-cov. Dengan batas ini, perubahan kode yang tidak disertai pengujian memadai tidak dapat digabungkan ke branch utama.
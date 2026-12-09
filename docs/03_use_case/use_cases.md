# Use Cases: NoteCLI

![Use Case Diagram](use_case_diagram.png)

## UC1: 

## UC2: 

## UC3: 

## UC4: List Catatan

- **Actor:** Pengguna
- **Requirement:** R4
- **Main Steps:**
    1. Pengguna mengetik `list` lalu enter
    2. Aplikasi menampilkan list seluruh catatan yang tersimpan 

## UC5: Search Catatan

- **Actor:** Pengguna
- **Requirement:** R5
- **Main Steps:**
    1. Pengguna mengetik `search <keyword>` atau `search <#tag>` lalu enter
    2. Aplikasi mencari catatan berdasarkan keyword atau tag
    3. Aplikasi menampilkan list catatan yang ditemukan
- **Wrong input:**
  - Keyword/tag kosong: Aplikasi menampilkan "Format: search \[keyword/tag\] Masukkan keyword atau tag yang ingin dicari"

## UC6: List Command Yang Tersedia

- **Actor:** Pengguna
- **Requirement:** R6
- **Main Steps:**
    1. Pengguna mengetik `help` lalu enter
    2. Aplikasi menampilkan list command yang tersedia beserta formatnya
- **Command hint:**
  - Saat start aplikasi: Aplikasi menampilkan "Gunakan `help` untuk melihat daftar command yang tersedia"
  - Input command tidak dikenali: Aplikasi menampilkan "Error: Command tidak dikenali. Gunakan `help` untuk melihat daftar command"

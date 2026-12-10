# Use Cases: NoteCLI

![Use Case Diagram](use_case_diagram.png)

## UC1: Add Catatan + Tag

- **Actor:** Pengguna
- **Requirement:** R1
- **Main Steps:**
    1. Pengguna mengetik `add <isi catatan> #<tag>` lalu enter
    2. Aplikasi memvalidasi input (isi catatan tidak boleh kosong)
    3. Aplikasi menyimpan catatan baru beserta tag-nya ke file JSON
    4. Aplikasi menampilkan konfirmasi `Catatan berhasil ditambahkan (ID: <id>)`
- **Wrong input:**
    - Isi catatan kosong: Aplikasi menampilkan `Format: add [isi catatan] #tag — Isi catatan tidak boleh kosong`
    - Tag tidak ditulis: Aplikasi tetap menyimpan catatan dengan tag `#untagged` (default)
    - Tag lebih dari satu: Aplikasi menyimpan seluruh tag yang ditulis (`#kuliah #tugas`)

## UC2: Delete Catatan

- **Actor:** Pengguna
- **Requirement:** R2
- **Precondition:** Minimal terdapat satu catatan yang tersimpan
- **Main Steps:**
    1. Pengguna mengetik `delete <id>` lalu enter
    2. Aplikasi mencari catatan berdasarkan ID yang dimasukkan
    3. Aplikasi menghapus catatan tersebut dari file JSON
    4. Aplikasi menampilkan `Catatan dengan ID <id> berhasil dihapus`
- **Wrong input:**
    - ID kosong: Aplikasi menampilkan `Format: delete [id] Masukkan ID catatan yang ingin dihapus`
    - ID tidak ditemukan: Aplikasi menampilkan `Error: Catatan dengan ID <id> tidak ditemukan`
    - ID bukan angka: Aplikasi menampilkan `Error: ID harus berupa angka`

## UC3:  Edit Catatan

- **Actor:** Pengguna
- **Requirement:** R3
- **Precondition:** Catatan dengan ID yang dimaksud sudah ada
- **Main Steps:**
    1. Pengguna mengetik `edit <id>` lalu enter
    2. Aplikasi menampilkan isi catatan dan tag saat ini
    3. Pengguna mengetik isi catatan baru dan/atau tag baru
    4. Aplikasi memperbarui data catatan pada file JSON
    5. Aplikasi menampilkan `Catatan berhasil diperbarui`
- **Wrong input:**
    - ID kosong: Aplikasi menampilkan `Format: edit [id] Masukkan ID catatan yang ingin diedit`
    - ID tidak ditemukan: Aplikasi menampilkan `Error: Catatan dengan ID <id> tidak ditemukan`
    - Input baru kosong: Aplikasi menampilkan `Error: Isi catatan tidak boleh kosong` dan perubahan dibatalkan

## UC4: List Catatan/Tag

- **Actor:** Pengguna
- **Requirement:** R4
- **Main Steps:**
    1. Pengguna mengetik `list` atau `list tag` lalu enter
    2. Aplikasi menampilkan list seluruh catatan atau tag yang tersimpan
- **Not found:**
    - Belum ada catatan/tag: Aplikasi menampilkan `Tidak ada catatan/tag yang tersimpan`

## UC5: Search Catatan

- **Actor:** Pengguna
- **Requirement:** R5
- **Main Steps:**
    1. Pengguna mengetik `search <keyword>` atau `searchtag <tag>` lalu enter
    2. Aplikasi mencari catatan berdasarkan keyword atau tag
    3. Aplikasi menampilkan list catatan yang ditemukan
- **Wrong input:**
    - Keyword kosong: Aplikasi menampilkan `Format: search [keyword]   Masukkan keyword yang ingin dicari`
    - Tag kosong: Aplikasi menampilkan `Format: searchtag [tag]   Masukkan tag yang ingin dicari`
- **Not found:**
    - Tidak ditemukan: Aplikasi menampilkan `Tidak ada catatan yang ditemukan`
    - Belum ada catatan: Aplikasi menampilkan `Tidak ada catatan yang tersimpan`

## UC6: List Command Yang Tersedia

- **Actor:** Pengguna
- **Requirement:** R6
- **Main Steps:**
    1. Pengguna mengetik `help` lalu enter
    2. Aplikasi menampilkan list command yang tersedia beserta formatnya
- **Command hint:**
    - Saat start aplikasi: Aplikasi menampilkan `Gunakan command help untuk melihat daftar command yang tersedia`
    - Input command tidak dikenali: Aplikasi menampilkan `Error: Command tidak dikenali. Gunakan command help untuk melihat daftar command`

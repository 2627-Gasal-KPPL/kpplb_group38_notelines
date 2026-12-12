# Design: Notelines

## Commands

| Command | What it does | Example |
|---------|--------------|---------|
| `add <isi catatan> [#tag]` | Menambahkan catatan baru beserta tag | `add demo kppl #kuliah` |
| `delete <id>` | Menghapus catatan berdasarkan id | `delete 1` |
| `edit <id>` | Mengubah isi catatan dan/atau tag berdasarkan id | `edit 1` |
| `list` | Menampilkan seluruh catatan yang tersimpan | `list` |
| `list tag` | Menampilkan seluruh tag yang tersimpan | `list tag` |
| `search <keyword>` | Mencari catatan berdasarkan keyword | `search kppl` |
| `searchtag <tag>` | Mencari catatan berdasarkan tag | `searchtag kuliah` |
| `help` | Menampilkan list command yang tersedia | `help` |

## Data Storage

Catatan disimpan pada `notes.json`:

```json
[
    {
        "id": 1,
        "tag": ["kuliah"],
        "content": "demo kppl"
    }
]
```

## Code Structure

| Function | Job | Req |
|----------|-----|-----|
| `main()` | Memuat catatan dari save file dan melakukan loop untuk input command | R7 |
| `parse_command()` | Mem-parsing input pengguna dan memanggil fungsi sesuai command | R1 |
| `add_note()` | Menambahkan catatan baru beserta tag dan menyimpannya ke save file | R1 |
| `delete_note()` | Menghapus catatan berdasarkan id dan memperbarui save file | R2 |
| `edit_note()` | Mengubah isi catatan dan/atau tag berdasarkan id dan memperbarui save file | R3 |
| `list_note()` | Menampilkan seluruh catatan yang tersimpan | R4 |
| `list_tag()` | Menampilkan seluruh tag yang tersimpan | R4 |
| `search()` | Mencari catatan berdasarkan keyword | R5 |
| `search_tag()` | Mencari catatan berdasarkan tag | R5 |
| `help()` | Menampilkan list command yang tersedia | R6 |

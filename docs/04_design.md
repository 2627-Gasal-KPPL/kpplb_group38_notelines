# Design: Notelines

## Commands

| Command | What it does | Example |
|---------|--------------|---------|
|  |  |  |
|  |  |  |
|  |  |  |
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
|  |  |  |
|  |  |  |
|  |  |  |
| `list_note()` | Menampilkan seluruh catatan yang tersimpan | R4 |
| `list_tag()` | Menampilkan seluruh tag yang tersimpan | R4 |
| `search()` | Mencari catatan berdasarkan keyword | R5 |
| `search_tag()` | Mencari catatan berdasarkan tag | R5 |
| `help()` | Menampilkan list command yang tersedia | R6 |
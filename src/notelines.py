import json
import os

NOTES_FILE = "notes.json"
notes = list()
tags = set()
next_id = 1


# ---------- Load / Save ----------

def load_notes():
    global next_id
    if not os.path.exists(NOTES_FILE):
        return
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        notes.extend(data)
        for note in notes:
            for tag in note["tag"]:
                tags.add(tag)
        # auto-increment id
        next_id = max((n["id"] for n in notes), default=0) + 1
    except (json.JSONDecodeError, KeyError):
        print("Error: File notes.json tidak valid. Menggunakan data kosong.")


def save_notes():
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)


# ---------- Main ----------

def main():
    load_notes()

    print("\n-- Notelines")
    print('Gunakan command "help" untuk melihat daftar command yang tersedia')

    while True:
        inputline = input("> ").strip()
        if not inputline:
            continue

        parts = inputline.split(maxsplit=1)
        command = parts[0]
        content = parts[1] if len(parts) == 2 else None
        parse_command(command, content)
        print()


def parse_command(command, content):
    match command.lower():
        case "add":
            add_note(content)
        case "delete":
            delete_note(content)
        case "edit":
            edit_note(content)
        case "list":
            if content is not None and content.lower().startswith("tag"):
                list_tag()
            else:
                list_note()
        case "search":
            search(content)
        case "searchtag":
            search_tag(content)
        case "help":
            show_help()
        case _:
            print('Error: Command tidak dikenali. Gunakan command "help" untuk melihat daftar command')


# ---------- Command: add ----------

def add_note(content):
    if content is None or not content.strip():
        print('Format: add [isi catatan] — Isi catatan tidak boleh kosong')
        return

    # pisahkan tag (#tag) dari isi catatan
    words = content.split()
    note_tags = [w[1:] for w in words if w.startswith("#")]
    text = " ".join(w for w in words if not w.startswith("#"))

    if not text:
        print('Error: Isi catatan tidak boleh kosong')
        return
    if not note_tags:
        note_tags = ["untagged"]

    global next_id
    note = {
        "id": next_id,
        "content": text,
        "tag": note_tags,
    }
    notes.append(note)
    tags.update(note_tags)
    next_id += 1

    save_notes()
    print(f'Catatan berhasil ditambahkan (ID: {note["id"]})')


# ---------- Command: delete ----------

def delete_note(content):
    if content is None or not content.strip():
        print('Format: delete [id] — Masukkan ID catatan yang ingin dihapus')
        return
    if not content.strip().isdigit():
        print("Error: ID harus berupa angka")
        return

    target_id = int(content.strip())
    for note in notes:
        if note["id"] == target_id:
            notes.remove(note)
            # rebuild tags
            tags.clear()
            for n in notes:
                tags.update(n["tag"])
            save_notes()
            print(f"Catatan dengan ID {target_id} berhasil dihapus")
            return

    print(f"Error: Catatan dengan ID {target_id} tidak ditemukan")


# ---------- Command: edit ----------

def edit_note(content):
    if content is None or not content.strip():
        print('Format: edit [id] — Masukkan ID catatan yang ingin diedit')
        return
    if not content.strip().isdigit():
        print("Error: ID harus berupa angka")
        return

    target_id = int(content.strip())
    for note in notes:
        if note["id"] == target_id:
            print(f'Isi saat ini : {note["content"]}')
            print(f'Tag saat ini : {", ".join(note["tag"])}')
            new_content = input("Isi baru (kosongkan untuk tetap): ").strip()
            new_tags_raw = input("Tag baru (pisahkan dengan spasi, tanpa #, kosongkan untuk tetap): ").strip()

            if new_content:
                note["content"] = new_content
            if new_tags_raw:
                note["tag"] = new_tags_raw.split()
                tags.update(note["tag"])

            save_notes()
            print("Catatan berhasil diperbarui")
            return

    print(f"Error: Catatan dengan ID {target_id} tidak ditemukan")


# ---------- Command: list ----------

def list_note():
    if len(notes) == 0:
        print("Tidak ada catatan yang tersimpan")
        return

    print("-- Catatan yang tersimpan")
    print("|  id | tag               | isi catatan")
    print("---------------------------------------------")
    for note in notes:
        tag_str = ", ".join(note["tag"])
        print(f'| {note["id"]:>3} | {tag_str:<17} | {note["content"]}')


def list_tag():
    if len(tags) == 0:
        print("Tidak ada tag yang tersimpan")
        return

    print("Tag yang tersimpan:")
    for tag in sorted(tags):
        print(" -  " + tag)


# ---------- Command: search ----------

def search(keyword):
    if keyword is None or not keyword.strip():
        print("Format: search [keyword] — Masukkan keyword yang ingin dicari")
        return
    if len(notes) == 0:
        print("Tidak ada catatan yang tersimpan")
        return

    keyword = keyword.strip()
    found = [n for n in notes if keyword.lower() in n["content"].lower()]

    print_notes(found, f'-- Catatan yang ditemukan dengan keyword "{keyword}"')


def search_tag(keyword):
    if keyword is None or not keyword.strip():
        print("Format: searchtag [tag] — Masukkan tag yang ingin dicari")
        return
    if len(notes) == 0:
        print("Tidak ada catatan yang tersimpan")
        return

    keyword = keyword.strip().lstrip("#")
    found = [n for n in notes if keyword in n["tag"]]

    print_notes(found, f'-- Catatan yang ditemukan dengan tag "#{keyword}"')


def print_notes(found, header):
    if len(found) == 0:
        print("Tidak ada catatan yang ditemukan")
        return

    print(header)
    print("|  id | tag               | isi catatan")
    print("---------------------------------------------")
    for note in found:
        tag_str = ", ".join(note["tag"])
        print(f'| {note["id"]:>3} | {tag_str:<17} | {note["content"]}')


# ---------- Command: help ----------

def show_help():
    print("""Command yang tersedia:
    "add [isi catatan] [#tag ...]"  -->  Menambahkan catatan baru (tag opsional)
    "delete [id catatan]"           -->  Hapus catatan dengan id tersebut
    "edit [id catatan]"             -->  Edit catatan dengan id tersebut
    "list"                          -->  Tampilkan list semua catatan yang tersimpan
    "list tag"                      -->  Tampilkan list semua tag catatan yang tersimpan
    "search [keyword]"              -->  Cari catatan berdasarkan keyword tersebut
    "searchtag [tag]"               -->  Cari catatan berdasarkan tag tersebut
    "help"                          -->  Menampilkan list ini""")


if __name__ == "__main__":
    main()

import json

notes = list()
tags = set()

def main():
    try:
        with open("notes.json", "r") as f:
            notes.extend(json.load(f))
            for note in notes:
                for tag in note["tag"]:
                    tags.add(tag)
    except FileNotFoundError:
        pass

    print("\n-- Notelines")
    print("Gunakan command \"help\" untuk melihat daftar command yang tersedia")

    while(True):
        # parse the first word as command and the rest as content
        inputline = input("> ").split(maxsplit = 1)
        if (len(inputline) == 1):
            command = inputline[0]
            parse_command(command, None)
        elif (len(inputline) == 2):
            (command, content) = inputline
            parse_command(command, content)
        print("")

def parse_command(command, content):
    match command.lower():
        case "list":
            if (content is None):
                list_note()
            elif (content.lower().startswith("tag")):
                list_tag()
            else:
                list_note()
        case "search":
            search(content)
        case "searchtag":
            search_tag(content)
        case "help":
            help()
        case _:
            print("Error: Command tidak dikenali. Gunakan command \"help\" untuk melihat daftar command")


def list_note():
    if (len(notes) == 0):
        print("Tidak ada catatan yang tersimpan")
        return
    
    print("-- Catatan yang tersimpan")
    print("|  id | tag | isi catatan |")
    print("----------------------")

    for note in notes:
        print(f"| {note["id"]:>3} | {", ".join(note["tag"])} | {note["content"]} |")

def list_tag():
    if (len(tags) == 0):
        print("Tidak ada tag yang tersimpan")
        return
    
    print("Tag yang tersimpan:")
    for tag in tags:
        print(" -  " + tag)

def search(keyword):
    if (len(notes) == 0):
        print("Tidak ada catatan yang tersimpan")
        return

    found = list()
    for note in notes:
        if (keyword in note["content"]):
            found.append(note)

    if (len(found) == 0):
        print(f"Tidak ada catatan yang ditemukan dengan keyword \"{keyword}\"")
    else:
        print(f"-- Catatan yang ditemukan dengan keyword \"{keyword}\"")
        print("| id | tag | isi catatan |")
        print("----------------------")
        for note in found:
            print(f"| {note["id"]:>3} | {", ".join(note["tag"])} | {note["content"]} |")

def search_tag(keyword):
    if (len(notes) == 0):
        print("Tidak ada catatan yang tersimpan")
        return

    found = list()
    for note in notes:
        for tag in note["tag"]:
            if (tag == keyword):
                found.append(note)
                break

    if (len(found) == 0):
        print(f"Tidak ada catatan yang ditemukan dengan tag \"{keyword}\"")
    else:
        print(f"-- Catatan yang ditemukan dengan tag \"{keyword}\"")
        print("| id | tag | isi catatan |")
        print("----------------------")
        for note in found:
            print(f"| {note["id"]:>3} | {", ".join(note["tag"])} | {note["content"]} |")

def help():
    print("""Command yang tersedia:
    "add [isi catatan]"  -->  Menambahkan catatan baru
    "delete [id catatan]"  -->  Hapus catatan dengan id tersebut
    "edit [id catatan]"  -->  Edit catatan dengan id tersebut
    "list"  -->  Tampilkan list semua catatan yang tersimpan
    "list tag"  -->  Tampilkan list semua tag catatan yang tersimpan
    "search [keyword]"  -->  Cari catatan berdasarkan keyword tersebut
    "searchtag [tag]"  -->  Cari catatan berdasarkan tag tersebut
    "help"  -->  Menampilkan list ini""")

main()
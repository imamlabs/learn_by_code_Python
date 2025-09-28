person = {"role":"tutor", "name":"Imam"}  # menetapkan nilai ke variabel 'person'
match person:  # pola pencocokan struktural (match)
    case {"role":"tutor", "name": name}:  # cabang pola yang dicocokkan (case)
        print("Tutor:", name)  # mencetak teks/nilai ke konsol
    case {"role":role}:  # cabang pola yang dicocokkan (case)
        print("Role:", role)  # mencetak teks/nilai ke konsol
    case _:  # cabang pola yang dicocokkan (case)
        print("Unknown")  # mencetak teks/nilai ke konsol

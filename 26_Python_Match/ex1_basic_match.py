lang = "id"  # menetapkan nilai ke variabel 'lang'
match lang:  # pola pencocokan struktural (match)
    case "id":  # cabang pola yang dicocokkan (case)
        print("Bahasa Indonesia")  # mencetak teks/nilai ke konsol
    case "en":  # cabang pola yang dicocokkan (case)
        print("English")  # mencetak teks/nilai ke konsol
    case _:  # cabang pola yang dicocokkan (case)
        print("Unknown")  # mencetak teks/nilai ke konsol

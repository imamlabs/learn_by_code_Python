x = 10  # menetapkan nilai ke variabel 'x'
match x:  # pola pencocokan struktural (match)
    case n if n % 2 == 0:  # cabang pola yang dicocokkan (case)
        print("even")  # mencetak teks/nilai ke konsol
    case _:  # cabang pola yang dicocokkan (case)
        print("odd")  # mencetak teks/nilai ke konsol

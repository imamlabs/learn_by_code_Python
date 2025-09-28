point = (0, 5)  # menetapkan nilai ke variabel 'point'
match point:  # pola pencocokan struktural (match)
    case (0, y):  # cabang pola yang dicocokkan (case)
        print("On Y axis with y =", y)  # mencetak teks/nilai ke konsol
    case (x, 0):  # cabang pola yang dicocokkan (case)
        print("On X axis with x =", x)  # mencetak teks/nilai ke konsol
    case (x, y):  # cabang pola yang dicocokkan (case)
        print("Point", x, y)  # mencetak teks/nilai ke konsol

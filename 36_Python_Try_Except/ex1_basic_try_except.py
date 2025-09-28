try:  # mulai blok penanganan error (try)
    x = 1 / 0  # menetapkan nilai ke variabel 'x'
except ZeroDivisionError:  # menangkap dan menangani jenis error tertentu
    print("Cannot divide by zero")  # mencetak teks/nilai ke konsol

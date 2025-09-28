def to_int_safe(s, default=None):  # definisikan fungsi 'to_int_safe'
    try:  # mulai blok penanganan error (try)
        return int(s)  # mengembalikan nilai dari fungsi
    except (TypeError, ValueError):  # menangkap dan menangani jenis error tertentu
        return default  # mengembalikan nilai dari fungsi
print(to_int_safe("42"))  # mencetak teks/nilai ke konsol
print(to_int_safe("not number", default=-1))  # mencetak teks/nilai ke konsol

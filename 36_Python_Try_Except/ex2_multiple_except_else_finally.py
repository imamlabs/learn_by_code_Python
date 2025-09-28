try:  # mulai blok penanganan error (try)
    val = int("42")  # menetapkan nilai ke variabel 'val'
except ValueError:  # menangkap dan menangani jenis error tertentu
    print("not a number")  # mencetak teks/nilai ke konsol
else:  # percabangan else: blok default jika semua kondisi False
    print("converted:", val)  # mencetak teks/nilai ke konsol
finally:  # blok yang selalu dieksekusi (cleanup/penutup)
    print("always runs")  # mencetak teks/nilai ke konsol

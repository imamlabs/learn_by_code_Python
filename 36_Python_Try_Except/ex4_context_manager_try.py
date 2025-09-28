try:  # mulai blok penanganan error (try)
    with open("file_that_does_not_exist.txt", "r", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
        print(f.read())  # mencetak teks/nilai ke konsol
except FileNotFoundError:  # menangkap dan menangani jenis error tertentu
    print("File not found handled cleanly")  # mencetak teks/nilai ke konsol

import os  # impor modul os
try:  # mulai blok penanganan error (try)
    os.remove("not_exist.txt")  # memanggil fungsi/modul untuk operasi terkait baris ini
except FileNotFoundError:  # menangkap dan menangani jenis error tertentu
    print("safe if missing")  # mencetak teks/nilai ke konsol

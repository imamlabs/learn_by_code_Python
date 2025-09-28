# In real usage, after installing, you would import the package:
try:  # mulai blok penanganan error (try)
    import math  # using stdlib as placeholder  # impor modul math
    print("module available")  # mencetak teks/nilai ke konsol
except ImportError:  # menangkap dan menangani jenis error tertentu
    print("module missing")  # mencetak teks/nilai ke konsol

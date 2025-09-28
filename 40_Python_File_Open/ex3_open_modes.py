# 'w' truncate, 'a' append, 'x' exclusive create
with open("demo_modes.txt", "w", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("first\n")  # menjalankan pernyataan Python
with open("demo_modes.txt", "a", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("append\n")  # menjalankan pernyataan Python
print(open("demo_modes.txt", "r", encoding="utf-8").read())  # mencetak teks/nilai ke konsol

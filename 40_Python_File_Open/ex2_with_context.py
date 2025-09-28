with open("demo_with.txt", "w", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("context manager auto-closes file")  # menjalankan pernyataan Python
print("done")  # mencetak teks/nilai ke konsol

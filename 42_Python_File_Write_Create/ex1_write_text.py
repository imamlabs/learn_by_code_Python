with open("write_demo.txt","w",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("Hello\n")  # menjalankan pernyataan Python
    f.writelines(["Line2\n","Line3\n"])  # menjalankan pernyataan Python
print("written")  # mencetak teks/nilai ke konsol

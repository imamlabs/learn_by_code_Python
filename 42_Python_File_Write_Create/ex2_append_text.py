with open("append_demo.txt","w",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("start\n")  # menjalankan pernyataan Python
with open("append_demo.txt","a",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("append\n")  # menjalankan pernyataan Python
print(open("append_demo.txt","r",encoding="utf-8").read())  # mencetak teks/nilai ke konsol

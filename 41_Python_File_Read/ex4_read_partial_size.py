open("size_demo.txt","w",encoding="utf-8").write("ABCDEFG")  # memanggil fungsi/modul untuk operasi terkait baris ini
with open("size_demo.txt","r",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    print(f.read(3))  # ABC  # mencetak teks/nilai ke konsol
    print(f.read(2))  # DE  # mencetak teks/nilai ke konsol

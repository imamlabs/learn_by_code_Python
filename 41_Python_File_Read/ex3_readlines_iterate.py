open("readlines_demo.txt","w",encoding="utf-8").write("\n".join(["x","y","z"]))  # memanggil fungsi/modul untuk operasi terkait baris ini
with open("readlines_demo.txt","r",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    for line in f.readlines():  # perulangan for: iterasi setiap elemen/angka
        print(line.strip())  # mencetak teks/nilai ke konsol

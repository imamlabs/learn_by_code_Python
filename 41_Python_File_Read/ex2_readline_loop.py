open("readline_demo.txt","w",encoding="utf-8").write("a\nb\nc\n")  # memanggil fungsi/modul untuk operasi terkait baris ini
with open("readline_demo.txt","r",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    while True:  # perulangan while: berjalan selama kondisi True
        line = f.readline()  # menetapkan nilai ke variabel 'line'
        if not line: break  # percabangan if: eksekusi jika kondisi bernilai True
        print(line.strip())  # mencetak teks/nilai ke konsol

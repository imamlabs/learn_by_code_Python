# Prepare demo file
open("read_demo.txt","w",encoding="utf-8").write("line1\nline2\nline3")  # memanggil fungsi/modul untuk operasi terkait baris ini
with open("read_demo.txt","r",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    print(f.read())  # mencetak teks/nilai ke konsol

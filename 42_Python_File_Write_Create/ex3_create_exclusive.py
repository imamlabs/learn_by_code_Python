# 'x' mode fails if file exists
fname = "exclusive_demo.txt"  # menetapkan nilai ke variabel 'fname'
import os  # impor modul os
if os.path.exists(fname):  # percabangan if: eksekusi jika kondisi bernilai True
    os.remove(fname)  # memanggil fungsi/modul untuk operasi terkait baris ini
with open(fname, "x", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write("created once")  # menjalankan pernyataan Python
print("ok")  # mencetak teks/nilai ke konsol

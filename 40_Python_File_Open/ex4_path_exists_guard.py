import os  # impor modul os
fname = "maybe.txt"  # menetapkan nilai ke variabel 'fname'
if not os.path.exists(fname):  # percabangan if: eksekusi jika kondisi bernilai True
    open(fname, "w", encoding="utf-8").write("created")  # memanggil fungsi/modul untuk operasi terkait baris ini
print("exists:", os.path.exists(fname))  # mencetak teks/nilai ke konsol

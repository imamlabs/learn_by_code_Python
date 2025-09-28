import os  # impor modul os
fname = "maybe_del.txt"  # menetapkan nilai ke variabel 'fname'
if os.path.exists(fname):  # percabangan if: eksekusi jika kondisi bernilai True
    os.remove(fname)  # memanggil fungsi/modul untuk operasi terkait baris ini
else:  # percabangan else: blok default jika semua kondisi False
    print("no file to delete")  # mencetak teks/nilai ke konsol
print("exists:", os.path.exists(fname))  # mencetak teks/nilai ke konsol

import os  # impor modul os
fname = "todelete.txt"  # menetapkan nilai ke variabel 'fname'
open(fname,"w").write("tmp")  # memanggil fungsi/modul untuk operasi terkait baris ini
os.remove(fname)  # memanggil fungsi/modul untuk operasi terkait baris ini
print("deleted:", not os.path.exists(fname))  # mencetak teks/nilai ke konsol

import os, shutil  # impor modul os, shutil
dname = "tmpdir"  # menetapkan nilai ke variabel 'dname'
os.makedirs(dname, exist_ok=True)  # memanggil fungsi/modul untuk operasi terkait baris ini
open(os.path.join(dname,"a.txt"),"w").write("x")  # memanggil fungsi/modul untuk operasi terkait baris ini
shutil.rmtree(dname)  # memanggil fungsi/modul untuk operasi terkait baris ini
print("dir removed:", not os.path.exists(dname))  # mencetak teks/nilai ke konsol

import re  # impor modul re
m = re.search(r"(\w+),\s*(\w+)", "Tangerang, Banten")  # menetapkan nilai ke variabel 'm'
if m:  # percabangan if: eksekusi jika kondisi bernilai True
    print("city:", m.group(1), "province:", m.group(2))  # mencetak teks/nilai ke konsol

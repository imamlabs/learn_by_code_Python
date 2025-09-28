# Simulating a tiny package (folder with __init__.py)
import os, importlib, types  # impor modul os, importlib, types
os.makedirs("pkg", exist_ok=True)  # memanggil fungsi/modul untuk operasi terkait baris ini
open("pkg/__init__.py","w").write("name='demo_pkg'\n")  # memanggil fungsi/modul untuk operasi terkait baris ini
open("pkg/util.py","w").write("def add(a,b): return a+b\n")  # memanggil fungsi/modul untuk operasi terkait baris ini
util = importlib.import_module("pkg.util")  # menetapkan nilai ke variabel 'util'
print(util.add(2,3))  # mencetak teks/nilai ke konsol

import json, tempfile, os  # impor modul json, tempfile, os
data = {"ok":True}  # menetapkan nilai ke variabel 'data'
fname = "sample.json"  # menetapkan nilai ke variabel 'fname'
with open(fname, "w", encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    json.dump(data, f, indent=2)  # memanggil fungsi/modul untuk operasi terkait baris ini
print("written:", os.path.getsize(fname), "bytes")  # mencetak teks/nilai ke konsol

import json  # impor modul json
s = '{"x": 1, "y": 2}'  # menetapkan nilai ke variabel 's'
def hook(d):  # definisikan fungsi 'hook'
    if "x" in d and "y" in d:  # percabangan if: eksekusi jika kondisi bernilai True
        return (d["x"], d["y"])  # mengembalikan nilai dari fungsi
    return d  # mengembalikan nilai dari fungsi
print(json.loads(s, object_hook=hook))  # mencetak teks/nilai ke konsol

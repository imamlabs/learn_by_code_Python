def describe(value):  # definisikan fungsi 'describe'
    print(f"{value!r} -> {type(value)}")  # mencetak teks/nilai ke konsol
for v in [10, 10.0, 10+0j, "10", True, [1], (1,), {1}, {"k":1}]:  # perulangan for: iterasi setiap elemen/angka
    describe(v)  # menjalankan pernyataan Python

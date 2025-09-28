def squares(limit):  # definisikan fungsi 'squares'
    for i in range(limit):  # perulangan for: iterasi setiap elemen/angka
        yield i*i  # menjalankan pernyataan Python
print(list(squares(5)))  # mencetak teks/nilai ke konsol

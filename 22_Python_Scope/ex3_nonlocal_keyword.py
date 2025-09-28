def outer():  # definisikan fungsi 'outer'
    x = 0  # menetapkan nilai ke variabel 'x'
    def inner():  # definisikan fungsi 'inner'
        nonlocal x  # menjalankan pernyataan Python
        x += 1  # menjalankan pernyataan Python
        return x  # mengembalikan nilai dari fungsi
    inner(); inner()  # menjalankan pernyataan Python
    return x  # mengembalikan nilai dari fungsi
print(outer())  # 2  # mencetak teks/nilai ke konsol

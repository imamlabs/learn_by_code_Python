def make_pow(p):  # definisikan fungsi 'make_pow'
    return lambda x: x**p  # mengembalikan nilai dari fungsi
sq = make_pow(2); cube = make_pow(3)  # menetapkan nilai ke variabel 'sq'
print(sq(4), cube(2))  # mencetak teks/nilai ke konsol

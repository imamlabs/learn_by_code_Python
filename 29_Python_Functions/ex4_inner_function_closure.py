def make_adder(x):  # definisikan fungsi 'make_adder'
    def adder(y):  # definisikan fungsi 'adder'
        return x + y  # mengembalikan nilai dari fungsi
    return adder  # mengembalikan nilai dari fungsi
add5 = make_adder(5)  # menetapkan nilai ke variabel 'add5'
print(add5(10))  # mencetak teks/nilai ke konsol

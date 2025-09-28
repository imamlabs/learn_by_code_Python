class Countdown:  # mendefinisikan kelas 'Countdown'
    def __init__(self, n): self.n = n  # definisikan fungsi '__init__'
    def __iter__(self): return self  # definisikan fungsi '__iter__'
    def __next__(self):  # definisikan fungsi '__next__'
        if self.n <= 0: raise StopIteration  # percabangan if: eksekusi jika kondisi bernilai True
        self.n -= 1  # menjalankan pernyataan Python
        return self.n + 1  # mengembalikan nilai dari fungsi
for x in Countdown(3):  # perulangan for: iterasi setiap elemen/angka
    print(x)  # mencetak teks/nilai ke konsol

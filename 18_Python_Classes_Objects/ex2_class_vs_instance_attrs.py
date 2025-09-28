class Counter:  # mendefinisikan kelas 'Counter'
    total_created = 0  # class attribute  # menetapkan nilai ke variabel 'total_created'
    def __init__(self):  # definisikan fungsi '__init__'
        Counter.total_created += 1  # menjalankan pernyataan Python
        self.count = 0  # instance attribute  # menetapkan nilai ke variabel 'self.count'
a, b = Counter(), Counter()  # menetapkan nilai ke variabel 'a, b'
print(Counter.total_created, a.count, b.count)  # mencetak teks/nilai ke konsol

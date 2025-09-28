class Bag:  # mendefinisikan kelas 'Bag'
    def __init__(self):  # definisikan fungsi '__init__'
        self.items = []  # menetapkan nilai ke variabel 'self.items'
b = Bag()  # menetapkan nilai ke variabel 'b'
b.items.append("book")  # menjalankan pernyataan Python
del b.items[0]  # menjalankan pernyataan Python
print(b.items)  # mencetak teks/nilai ke konsol

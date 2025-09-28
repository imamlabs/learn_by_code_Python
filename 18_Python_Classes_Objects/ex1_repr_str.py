class User:  # mendefinisikan kelas 'User'
    def __init__(self, name):  # definisikan fungsi '__init__'
        self.name = name  # menetapkan nilai ke variabel 'self.name'
    def __repr__(self):  # definisikan fungsi '__repr__'
        return f"User(name={self.name!r})"  # mengembalikan nilai dari fungsi
    def __str__(self):  # definisikan fungsi '__str__'
        return self.name  # mengembalikan nilai dari fungsi
u = User("Imam")  # menetapkan nilai ke variabel 'u'
print(repr(u))  # mencetak teks/nilai ke konsol
print(str(u))  # mencetak teks/nilai ke konsol

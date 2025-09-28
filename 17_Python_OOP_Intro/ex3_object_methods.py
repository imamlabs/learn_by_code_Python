class Person:  # mendefinisikan kelas 'Person'
    def __init__(self, name):  # definisikan fungsi '__init__'
        self.name = name  # menetapkan nilai ke variabel 'self.name'
    def greet(self):  # definisikan fungsi 'greet'
        return f"Hello, {self.name}!"  # mengembalikan nilai dari fungsi
print(Person("Imam").greet())  # mencetak teks/nilai ke konsol

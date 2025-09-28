class Person:  # mendefinisikan kelas 'Person'
    def __init__(self, name, age):  # definisikan fungsi '__init__'
        self.name = name  # menetapkan nilai ke variabel 'self.name'
        self.age = age  # menetapkan nilai ke variabel 'self.age'
p = Person("Imam", 30)  # menetapkan nilai ke variabel 'p'
print(p.name, p.age)  # mencetak teks/nilai ke konsol

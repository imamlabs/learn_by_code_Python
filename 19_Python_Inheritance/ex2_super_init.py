class Person:  # mendefinisikan kelas 'Person'
    def __init__(self, name):  # definisikan fungsi '__init__'
        self.name = name  # menetapkan nilai ke variabel 'self.name'
class Student(Person):  # mendefinisikan kelas 'Student'
    def __init__(self, name, sid):  # definisikan fungsi '__init__'
        super().__init__(name)  # menjalankan pernyataan Python
        self.sid = sid  # menetapkan nilai ke variabel 'self.sid'
s = Student("Imam", "A01")  # menetapkan nilai ke variabel 's'
print(s.name, s.sid)  # mencetak teks/nilai ke konsol

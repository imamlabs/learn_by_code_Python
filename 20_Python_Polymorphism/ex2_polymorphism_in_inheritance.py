class Shape:  # mendefinisikan kelas 'Shape'
    def area(self): raise NotImplementedError  # definisikan fungsi 'area'
class Square(Shape):  # mendefinisikan kelas 'Square'
    def __init__(self, s): self.s = s  # definisikan fungsi '__init__'
    def area(self): return self.s * self.s  # definisikan fungsi 'area'
class Circle(Shape):  # mendefinisikan kelas 'Circle'
    def __init__(self, r): self.r = r  # definisikan fungsi '__init__'
    def area(self):   # definisikan fungsi 'area'
        import math  # impor modul math
        return math.pi * self.r*self.r  # mengembalikan nilai dari fungsi
for obj in [Square(2), Circle(1)]:  # perulangan for: iterasi setiap elemen/angka
    print(type(obj).__name__, obj.area())  # mencetak teks/nilai ke konsol

class Vector:  # mendefinisikan kelas 'Vector'
    def __init__(self, x, y): self.x, self.y = x, y  # definisikan fungsi '__init__'
    def __add__(self, other): return Vector(self.x+other.x, self.y+other.y)  # definisikan fungsi '__add__'
    def __repr__(self): return f"V({self.x},{self.y})"  # definisikan fungsi '__repr__'
print(Vector(1,2) + Vector(3,4))  # mencetak teks/nilai ke konsol

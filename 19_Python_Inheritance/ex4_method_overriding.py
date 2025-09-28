class Base:  # mendefinisikan kelas 'Base'
    def calc(self, x): return x + 1  # definisikan fungsi 'calc'
class Child(Base):  # mendefinisikan kelas 'Child'
    def calc(self, x): return super().calc(x) * 2  # definisikan fungsi 'calc'
print(Child().calc(3))  # (3+1)*2 = 8  # mencetak teks/nilai ke konsol

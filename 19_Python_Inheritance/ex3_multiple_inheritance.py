class A:   # mendefinisikan kelas 'A'
    def a(self): return "A"  # definisikan fungsi 'a'
class B:  # mendefinisikan kelas 'B'
    def b(self): return "B"  # definisikan fungsi 'b'
class C(A, B):   # mendefinisikan kelas 'C'
    pass  # menjalankan pernyataan Python
c = C()  # menetapkan nilai ke variabel 'c'
print(c.a(), c.b())  # mencetak teks/nilai ke konsol

class MathUtil:  # mendefinisikan kelas 'MathUtil'
    factor = 2  # menetapkan nilai ke variabel 'factor'
    @classmethod  # menerapkan decorator pada fungsi/kelas berikutnya
    def with_factor(cls, x):  # definisikan fungsi 'with_factor'
        return x * cls.factor  # mengembalikan nilai dari fungsi
    @staticmethod  # menerapkan decorator pada fungsi/kelas berikutnya
    def add(a, b):  # definisikan fungsi 'add'
        return a + b  # mengembalikan nilai dari fungsi
print(MathUtil.with_factor(5), MathUtil.add(3,4))  # mencetak teks/nilai ke konsol

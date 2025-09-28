def prefix(p):  # definisikan fungsi 'prefix'
    def deco(fn):  # definisikan fungsi 'deco'
        def wrap(*a, **k):  # definisikan fungsi 'wrap'
            print(p, end=" ")  # mencetak teks/nilai ke konsol
            return fn(*a, **k)  # mengembalikan nilai dari fungsi
        return wrap  # mengembalikan nilai dari fungsi
    return deco  # mengembalikan nilai dari fungsi
@prefix("[LOG]")  # menerapkan decorator pada fungsi/kelas berikutnya
def add(a,b): return a+b  # definisikan fungsi 'add'
print(add(2,3))  # mencetak teks/nilai ke konsol

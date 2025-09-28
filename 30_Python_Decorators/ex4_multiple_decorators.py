def upper(fn):  # definisikan fungsi 'upper'
    def w(*a, **k): return fn(*a, **k).upper()  # definisikan fungsi 'w'
    return w  # mengembalikan nilai dari fungsi
def exclaim(fn):  # definisikan fungsi 'exclaim'
    def w(*a, **k): return fn(*a, **k) + "!"  # definisikan fungsi 'w'
    return w  # mengembalikan nilai dari fungsi
@exclaim  # menerapkan decorator pada fungsi/kelas berikutnya
@upper  # menerapkan decorator pada fungsi/kelas berikutnya
def greet(): return "hello"  # definisikan fungsi 'greet'
print(greet())  # mencetak teks/nilai ke konsol

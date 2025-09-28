import functools  # impor modul functools
def deco(fn):  # definisikan fungsi 'deco'
    @functools.wraps(fn)  # menerapkan decorator pada fungsi/kelas berikutnya
    def wrap(*a, **k):  # definisikan fungsi 'wrap'
        return fn(*a, **k)  # mengembalikan nilai dari fungsi
    return wrap  # mengembalikan nilai dari fungsi
@deco  # menerapkan decorator pada fungsi/kelas berikutnya
def hello(): """docstring"""; return "ok"  # definisikan fungsi 'hello'
print(hello.__name__, hello.__doc__)  # mencetak teks/nilai ke konsol

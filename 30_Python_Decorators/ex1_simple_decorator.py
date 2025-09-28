def logger(fn):  # definisikan fungsi 'logger'
    def wrapper(*a, **kw):  # definisikan fungsi 'wrapper'
        print("calling", fn.__name__)  # mencetak teks/nilai ke konsol
        return fn(*a, **kw)  # mengembalikan nilai dari fungsi
    return wrapper  # mengembalikan nilai dari fungsi
@logger  # menerapkan decorator pada fungsi/kelas berikutnya
def say(name):   # definisikan fungsi 'say'
    return f"Hi, {name}!"  # mengembalikan nilai dari fungsi
print(say("Imam"))  # mencetak teks/nilai ke konsol

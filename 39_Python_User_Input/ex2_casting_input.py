import sys  # impor modul sys
def get_age():  # definisikan fungsi 'get_age'
    if sys.stdin.isatty():  # percabangan if: eksekusi jika kondisi bernilai True
        return int(input("Age: "))  # mengembalikan nilai dari fungsi
    return 30  # fallback for non-interactive run  # mengembalikan nilai dari fungsi
age = get_age()  # menetapkan nilai ke variabel 'age'
print("age + 1 =", age + 1)  # mencetak teks/nilai ke konsol

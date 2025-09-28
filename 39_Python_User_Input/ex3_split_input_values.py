import sys  # impor modul sys
if sys.stdin.isatty():  # percabangan if: eksekusi jika kondisi bernilai True
    raw = input("Enter three numbers separated by space: ")  # menetapkan nilai ke variabel 'raw'
else:  # percabangan else: blok default jika semua kondisi False
    raw = "3 4 5"  # menetapkan nilai ke variabel 'raw'
a, b, c = map(int, raw.split())  # menetapkan nilai ke variabel 'a, b, c'
print("sum =", a + b + c)  # mencetak teks/nilai ke konsol

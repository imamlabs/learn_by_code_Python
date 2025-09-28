import sys  # impor modul sys
# If running interactively, ask user; otherwise use fallback
if sys.stdin.isatty():  # percabangan if: eksekusi jika kondisi bernilai True
    name = input("Your name: ")  # menetapkan nilai ke variabel 'name'
else:  # percabangan else: blok default jika semua kondisi False
    name = "Imam (fallback)"  # menetapkan nilai ke variabel 'name'
print("Hello,", name)  # mencetak teks/nilai ke konsol

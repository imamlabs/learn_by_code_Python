import sys  # impor modul sys
choices = {"1":"Say Hello", "2":"Exit"}  # menetapkan nilai ke variabel 'choices'
if sys.stdin.isatty():  # percabangan if: eksekusi jika kondisi bernilai True
    choice = input("1) Hello  2) Exit -> ")  # menetapkan nilai ke variabel 'choice'
else:  # percabangan else: blok default jika semua kondisi False
    choice = "1"  # menetapkan nilai ke variabel 'choice'
if choice == "1":  # percabangan if: eksekusi jika kondisi bernilai True
    print("Hello!")  # mencetak teks/nilai ke konsol
else:  # percabangan else: blok default jika semua kondisi False
    print("Bye!")  # mencetak teks/nilai ke konsol

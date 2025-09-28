n = 12  # menetapkan nilai ke variabel 'n'
if n % 2 == 0:  # percabangan if: eksekusi jika kondisi bernilai True
    if n % 3 == 0:  # percabangan if: eksekusi jika kondisi bernilai True
        print("divisible by 2 and 3")  # mencetak teks/nilai ke konsol
    else:  # percabangan else: blok default jika semua kondisi False
        print("divisible by 2 only")  # mencetak teks/nilai ke konsol
else:  # percabangan else: blok default jika semua kondisi False
    print("odd")  # mencetak teks/nilai ke konsol

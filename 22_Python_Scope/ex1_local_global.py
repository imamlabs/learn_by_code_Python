x = "global"  # menetapkan nilai ke variabel 'x'
def func():  # definisikan fungsi 'func'
    x = "local"  # menetapkan nilai ke variabel 'x'
    print("inside:", x)  # mencetak teks/nilai ke konsol
func()  # menjalankan pernyataan Python
print("outside:", x)  # mencetak teks/nilai ke konsol

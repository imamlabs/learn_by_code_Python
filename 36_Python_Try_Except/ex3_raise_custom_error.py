def withdraw(balance, amount):  # definisikan fungsi 'withdraw'
    if amount > balance:  # percabangan if: eksekusi jika kondisi bernilai True
        raise ValueError("Insufficient funds")  # mengangkat/memicu exception secara eksplisit
    return balance - amount  # mengembalikan nilai dari fungsi
try:  # mulai blok penanganan error (try)
    withdraw(100, 150)  # menjalankan pernyataan Python
except ValueError as e:  # menangkap dan menangani jenis error tertentu
    print("Error:", e)  # mencetak teks/nilai ke konsol

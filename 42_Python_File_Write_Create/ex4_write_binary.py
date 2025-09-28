data = bytes([0,1,2,3,255])  # menetapkan nilai ke variabel 'data'
with open("bin_demo.bin","wb") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write(data)  # menjalankan pernyataan Python
print("binary bytes written:", len(data))  # mencetak teks/nilai ke konsol

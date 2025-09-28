# Example of contents for requirements.txt
example = "requests==2.32.3\nflask>=3.0.0\n"  # menetapkan nilai ke variabel 'example'
with open("requirements.txt","w",encoding="utf-8") as f:  # menggunakan context manager (otomatis handle open/close)
    f.write(example)  # menjalankan pernyataan Python
print("requirements.txt written")  # mencetak teks/nilai ke konsol

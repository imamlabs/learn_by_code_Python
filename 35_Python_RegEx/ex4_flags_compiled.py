import re  # impor modul re
pattern = re.compile(r"hello", re.IGNORECASE)  # menetapkan nilai ke variabel 'pattern'
print(bool(pattern.search("HeLLo world")))  # mencetak teks/nilai ke konsol

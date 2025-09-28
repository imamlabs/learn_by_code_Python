import re  # impor modul re
txt = "Hello, Imam"  # menetapkan nilai ke variabel 'txt'
m = re.search(r"Imam", txt)  # menetapkan nilai ke variabel 'm'
print(bool(m), m.span() if m else None)  # mencetak teks/nilai ke konsol

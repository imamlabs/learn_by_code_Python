import re  # impor modul re
txt = "one two 2 three 3"  # menetapkan nilai ke variabel 'txt'
print(re.findall(r"\d+", txt))  # mencetak teks/nilai ke konsol
print(re.sub(r"\d+", "#", txt))  # mencetak teks/nilai ke konsol

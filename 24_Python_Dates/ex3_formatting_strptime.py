import datetime as dt  # impor modul datetime as dt
s = "21/03/2025 14:30"  # menetapkan nilai ke variabel 's'
d = dt.datetime.strptime(s, "%d/%m/%Y %H:%M")  # menetapkan nilai ke variabel 'd'
print(d)  # mencetak teks/nilai ke konsol

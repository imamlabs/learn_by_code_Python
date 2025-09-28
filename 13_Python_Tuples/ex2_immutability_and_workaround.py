t = ("a", "b", "c")  # menetapkan nilai ke variabel 't'
# Tuples are immutable; to "modify", convert to list then back
l = list(t)  # menetapkan nilai ke variabel 'l'
l[1] = "B"  # menetapkan nilai ke variabel 'l[1]'
t = tuple(l)  # menetapkan nilai ke variabel 't'
print(t)  # mencetak teks/nilai ke konsol

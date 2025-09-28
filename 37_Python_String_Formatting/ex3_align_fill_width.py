# Alignment and width
for w in [5, 10]:  # perulangan for: iterasi setiap elemen/angka
    print("{:>{w}} | {:^{w}} | {:<{w}}".format("R", "C", "L", w=w))  # mencetak teks/nilai ke konsol

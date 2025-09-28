# Format specifiers for numbers
price = 1234.5678  # menetapkan nilai ke variabel 'price'
print("Price: {p:.2f}".format(p=price))   # 2 decimals  # mencetak teks/nilai ke konsol
print("Percent: {0:.1%}".format(0.875))  # percentage  # mencetak teks/nilai ke konsol
print("Hex: {0:#x}".format(255))         # hex with 0x  # mencetak teks/nilai ke konsol

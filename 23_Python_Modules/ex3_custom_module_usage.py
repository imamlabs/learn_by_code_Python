# Create a simple module inline via exec for demo purposes
code = "def greet(n):\n    return f'Hi, {n}!'\n"  # menetapkan nilai ke variabel 'code'
open("mymod.py","w", encoding="utf-8").write(code)  # memanggil fungsi/modul untuk operasi terkait baris ini
import mymod  # impor modul mymod
print(mymod.greet("Imam"))  # mencetak teks/nilai ke konsol

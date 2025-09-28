import os  # impor modul os
os.environ["APP_ENV"] = "development"  # menetapkan nilai ke variabel 'os.environ["APP_ENV"]'
print("APP_ENV =", os.getenv("APP_ENV"))  # mencetak teks/nilai ke konsol

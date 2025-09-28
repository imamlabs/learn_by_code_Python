import sys, os  # impor modul sys, os
in_venv = (hasattr(sys, 'real_prefix') or  # menetapkan nilai ke variabel 'in_venv'
           (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix))  # menjalankan pernyataan Python
print("Running inside venv:", in_venv)  # mencetak teks/nilai ke konsol

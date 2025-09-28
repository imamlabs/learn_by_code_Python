import sys, site  # impor modul sys, site
print("prefix:", sys.prefix)  # mencetak teks/nilai ke konsol
print("site-packages:", site.getsitepackages() if hasattr(site, 'getsitepackages') else "N/A")  # mencetak teks/nilai ke konsol

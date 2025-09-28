# Typical virtual environment commands (printed only)
cmds = [  # menetapkan nilai ke variabel 'cmds'
    "python -m venv .venv",  # menjalankan pernyataan Python
    "source .venv/bin/activate  # on Linux/macOS",  # menjalankan pernyataan Python
    ".venv\\Scripts\\activate  # on Windows",  # menjalankan pernyataan Python
    "python -m pip install -r requirements.txt",  # menjalankan pernyataan Python
    "deactivate",  # menjalankan pernyataan Python
]  # menjalankan pernyataan Python
print("\n".join(cmds))  # mencetak teks/nilai ke konsol

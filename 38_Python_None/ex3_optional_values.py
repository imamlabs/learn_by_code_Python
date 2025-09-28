def find_user(users, name):  # definisikan fungsi 'find_user'
    for u in users:  # perulangan for: iterasi setiap elemen/angka
        if u.get("name") == name:  # percabangan if: eksekusi jika kondisi bernilai True
            return u  # mengembalikan nilai dari fungsi
    return None  # mengembalikan nilai dari fungsi
users = [{"name":"Ani"}, {"name":"Budi"}]  # menetapkan nilai ke variabel 'users'
print(find_user(users, "Budi"))  # mencetak teks/nilai ke konsol
print(find_user(users, "Cici"))  # mencetak teks/nilai ke konsol

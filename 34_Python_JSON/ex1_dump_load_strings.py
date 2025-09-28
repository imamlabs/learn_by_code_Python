import json  # impor modul json
data = {"name":"Imam","age":30,"skills":["FE","BE"]}  # menetapkan nilai ke variabel 'data'
s = json.dumps(data)  # menetapkan nilai ke variabel 's'
obj = json.loads(s)  # menetapkan nilai ke variabel 'obj'
print(s)  # mencetak teks/nilai ke konsol
print(obj["name"])  # mencetak teks/nilai ke konsol

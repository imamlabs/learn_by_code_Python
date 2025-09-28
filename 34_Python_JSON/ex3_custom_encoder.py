import json, datetime as dt  # impor modul json, datetime as dt
class DTEncoder(json.JSONEncoder):  # mendefinisikan kelas 'DTEncoder'
    def default(self, o):  # definisikan fungsi 'default'
        if isinstance(o, dt.datetime):  # percabangan if: eksekusi jika kondisi bernilai True
            return o.isoformat()  # mengembalikan nilai dari fungsi
        return super().default(o)  # mengembalikan nilai dari fungsi
print(json.dumps({"now": dt.datetime(2025,1,1)}, cls=DTEncoder))  # mencetak teks/nilai ke konsol

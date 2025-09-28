class Temperature:  # mendefinisikan kelas 'Temperature'
    def __init__(self, celsius):  # definisikan fungsi '__init__'
        self._c = celsius  # menetapkan nilai ke variabel 'self._c'
    @property  # menerapkan decorator pada fungsi/kelas berikutnya
    def celsius(self):  # definisikan fungsi 'celsius'
        return self._c  # mengembalikan nilai dari fungsi
    @celsius.setter  # menerapkan decorator pada fungsi/kelas berikutnya
    def celsius(self, value):  # definisikan fungsi 'celsius'
        if value < -273.15:  # percabangan if: eksekusi jika kondisi bernilai True
            raise ValueError("Below absolute zero")  # mengangkat/memicu exception secara eksplisit
        self._c = value  # menetapkan nilai ke variabel 'self._c'
t = Temperature(25)  # menetapkan nilai ke variabel 't'
t.celsius = 30  # menetapkan nilai ke variabel 't.celsius'
print(t.celsius)  # mencetak teks/nilai ke konsol

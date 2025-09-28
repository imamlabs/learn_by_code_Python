score = 82  # menetapkan nilai ke variabel 'score'
if score >= 90:  # percabangan if: eksekusi jika kondisi bernilai True
    grade = "A"  # menetapkan nilai ke variabel 'grade'
elif score >= 80:  # percabangan elif: kondisi alternatif jika sebelumnya False
    grade = "B"  # menetapkan nilai ke variabel 'grade'
elif score >= 70:  # percabangan elif: kondisi alternatif jika sebelumnya False
    grade = "C"  # menetapkan nilai ke variabel 'grade'
else:  # percabangan else: blok default jika semua kondisi False
    grade = "D"  # menetapkan nilai ke variabel 'grade'
print("grade =", grade)  # mencetak teks/nilai ke konsol

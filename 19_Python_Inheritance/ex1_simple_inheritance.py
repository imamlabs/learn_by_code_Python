class Animal:  # mendefinisikan kelas 'Animal'
    def speak(self):  # definisikan fungsi 'speak'
        return "sound"  # mengembalikan nilai dari fungsi
class Dog(Animal):  # mendefinisikan kelas 'Dog'
    def speak(self):  # definisikan fungsi 'speak'
        return "woof"  # mengembalikan nilai dari fungsi
print(Dog().speak())  # mencetak teks/nilai ke konsol

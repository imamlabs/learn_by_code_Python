class Cat:   # mendefinisikan kelas 'Cat'
    def speak(self): return "meow"  # definisikan fungsi 'speak'
class Dog:  # mendefinisikan kelas 'Dog'
    def speak(self): return "woof"  # definisikan fungsi 'speak'
def talk(animal):   # definisikan fungsi 'talk'
    print(animal.speak())  # mencetak teks/nilai ke konsol
talk(Cat()); talk(Dog())  # menjalankan pernyataan Python

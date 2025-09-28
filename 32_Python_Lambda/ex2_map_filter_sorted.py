nums = [5,2,8,1,3]  # menetapkan nilai ke variabel 'nums'
print(list(map(lambda x: x*2, nums)))  # mencetak teks/nilai ke konsol
print(list(filter(lambda x: x%2==0, nums)))  # mencetak teks/nilai ke konsol
print(sorted(nums, key=lambda x: -x))  # mencetak teks/nilai ke konsol

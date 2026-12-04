# ### 1. **Listdagi Integer Turlarini Aniqlash**

# **Masala Sharti:**

# Berilgan listdagi nechta integer turi mavjudligini aniqlovchi dastur tuzing.


import os
os.system("cls")
arr = [1, "salom", 2.5, 3, 4, "hello"]

count = 0

for i in arr:
    if type(i) == int:
        count += 1

print(count)
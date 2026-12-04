# ### 5. **Nusxa Olingan Listni Darajalash**

# **Masala Sharti:**

# Berilgan listdan nusxa olib, juft indexdagi elementlarni kvadratga, toq indexdagilarni esa kubga ko'taring.


arr = [1, 2, 3, 4, 5]

yangi = arr.copy()

for i in range(len(yangi)):
    if i % 2 == 0:
        yangi[i] **= 2
    else:
        yangi[i] **= 3

print(yangi)
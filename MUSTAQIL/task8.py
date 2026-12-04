### 8. Masala: Tupledagi Har Bir Elementni Ikki Martaga Ko'paytirish

# **Shart:** Tupledagi har bir elementni ikki martaga ko'paytirib, fresh tuple yarating.

arr = (1, 2, 3, 4, 5)

fresh = ()

for i in arr:
    fresh += (i * 2,)

print(fresh)
# ### 9. **Ro'yxatni Birlashtirish**

# **Masala Sharti:**

# Berilgan ro'yxatni 1 dan `n` gacha bo'lgan raqamlar bilan birlashtirib, yangi ro'yxat hosil qiling.

arr = []

n = int(input("List uzunligi: "))

for i in range(n):
    arr.append(int(input()))

son = int(input("n = "))

for i in range(1, son + 1):
    arr.append(i)

print(arr)
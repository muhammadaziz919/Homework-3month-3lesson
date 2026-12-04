# ### 8. **Palindromlarni Aniqlash**

# **Masala Sharti:**

# Berilgan listdagi har bir element palindrom ekanligini aniqlang.


arr = ["kiyik", "olma", "non", "12321"]

for i in arr:
    if i == i[::-1]:
        print(i, "Palindrom")
    else:
        print(i, "Palindrom emas")
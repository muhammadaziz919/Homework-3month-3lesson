# ### 4. **List Elementlarining Tipini Aniqlash**

# **Masala Sharti:**

# Berilgan listdagi har bir elementni uning tipiga almashtiring.

arr = [1, "salom", 2.5, True]

yangi = []

for i in arr:
    yangi.append(type(i))

print(yangi)
# ### 3. **Satrlarning Birinchi va Oxirgi Belgisini Tekshirish**

# **Masala Sharti:**

# Satr uzunligi 2 va undan ortiq bo'lgan, birinchi va oxirgi belgilari bir xil bo'lgan satrlar sonini hisoblang.


arr = ["olma", "aka", "non", "kitob", "alla"]

count = 0

for i in arr:
    if len(i) >= 2 and i[0] == i[-1]:
        count += 1

print(count)
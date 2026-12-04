# ### **11. Nol raqamlarni listning oxiriga o‘tkazish**

# **Masala sharti:**

# Berilgan listdagi barcha `0` raqamlarni listning oxiriga o'tkazing. Bunda sortlash amalidan foydalanmang.


arr = [0, 1, 0, 3, 12, 0, 5]

yangi = []

for i in arr:
    if i != 0:
        yangi.append(i)

for i in arr:
    if i == 0:
        yangi.append(i)

print(yangi)
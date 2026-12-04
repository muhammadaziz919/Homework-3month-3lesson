# # 8-masala. Tuplelarni elementlar soni bo'yicha guruhlash

# ### Vazifa

# Tuplelardan iborat list berilgan.

# Har xil uzunlikdagi tuplelar sonini hisoblang.

# Natijani `(uzunlik, soni)` tuplelari ko'rinishidagi list sifatida qaytaring.

# ### Misol

import os 
os. system ("cls")


items = [
    (1, 2),
    (3,),
    (4, 5),
    (6, 7, 8),
    (9,),
    (10, 11, 12)
]

yangi = []

for i in items:
    uzunlik = len(i)
    bor = False

    for j in yangi:
        if j[0] == uzunlik:
            bor = True
            break

    if bor:
        for j in range(len(yangi)):
            if yangi[j][0] == uzunlik:
                yangi[j] = (uzunlik, yangi[j][1] + 1)
    else:
        yangi.append((uzunlik, 1))

print(yangi)
# # 6-masala. Tuplelar orasidan eng uzunini topish

# ### Vazifa

# Tuplelardan iborat list berilgan.

# Elementlari soni eng ko'p bo'lgan tuple ni chiqaring.

import os 
os. system ("cls")

items= [
    (1,2),
    (3,4,5,6),
    (7,),
    (8,9,10)
]

largest = items[0]

for i in items:
    if len(i) > len(largest):
        largest = i

        print(largest)
# # 1-masala. Juft indekslardagi maksimum

# ### Vazifa

# List berilgan.

# Faqat juft indekslarda joylashgan elementlar ichidan eng kattasini toping.

import os
os. system ("cls")

num = [8, 2, 15, 6, 9, 20, 13]

new = []

for i in range(len(num)):
    if i % 2 ==0:
        new.append(num[i])
        
print (max(new))
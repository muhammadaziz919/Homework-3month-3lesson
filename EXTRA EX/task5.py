# # 5-masala. Faqat yagona elementlarni saqlash

# ### Vazifa

# List berilgan.

# Faqat bir marta uchraydigan elementlardan yangi list hosil qiling.

# Tartib saqlansin.

import os 
os. system ("cls")

nums= [4,7,4,8,9,8,2,5]

new = []
for i in nums:
   if nums.count(i) ==1:
      new.append(i)


print(new)
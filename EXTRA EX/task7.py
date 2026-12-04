# # 7-masala. Qo'shni elementlar farqi

# ### Vazifa

# List berilgan.

# Qo'shni elementlar orasidagi mutlaq farqlardan yangi list hosil qiling.


import os
os. system ("cls")

nums= [10,7,15,20]

new = []

for i in range (len(nums) -1):
    new.append(abs(nums[i] - nums[i + 1]))

print(new)
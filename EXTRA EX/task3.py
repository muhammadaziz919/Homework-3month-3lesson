# # 3-masala. Eng ko'p uchraydigan son

# ### Vazifa

# List berilgan.

# Eng ko'p uchraydigan elementni toping.

# Agar bir nechta bo'lsa, birinchi uchraganini chiqaring.    


nums = [3, 5, 2, 5, 1, 3, 5, 2, 2]

popular = nums[0]

for i in nums:
    if nums.count(i) > nums.count(popular):
        popular = i

print(popular)
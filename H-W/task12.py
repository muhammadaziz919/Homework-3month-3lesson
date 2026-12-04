# ### **. Toq indexdagi qiymatlarni kvadratga ko'tarish**

# **Masala sharti:**

# Berilgan ikki o'lchamli listda, har bir elementning toq indeksdagi qiymatlarini kvadratga ko'tarib, o'sha joyida o'zgartiring.


arr = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if j % 2 != 0:
            arr[i][j] **= 2

print(arr)
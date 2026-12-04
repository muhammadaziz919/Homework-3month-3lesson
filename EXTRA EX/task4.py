# # 4-masala. Tuplelar orasidan eng katta yig'indi

# ### Vazifa

# Har bir tuple ichidagi sonlar yig'indisini hisoblang.

# Yig'indisi eng katta tuple ni chiqaring.

data = [
    (1, 2, 3),
    (7, 5),
    (2, 2, 2, 2),
    (9,)
]

big = data[0]

for i in data:
    if sum(i) > sum(big):
        big = i

print(big)
# ### 14. Masala: Tupledagi Har Bir Elementni String Ko'rinishida Chiqarish

# **Shart:** Tupledagi har bir elementni string shaklida chiqarib, yangi tuple hosil qiling.


arr = (1, 2, 3, 4, 5)

nw = ()

for i in arr:
    nw += (str(i),)

print(nw)
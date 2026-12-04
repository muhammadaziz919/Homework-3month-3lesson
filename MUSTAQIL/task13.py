# ### 13. Masala: Listdagi Takroriy Elementlarni O'chirish

# **Shart:** Listdagi takroriy elementlarni o'chirib, yangi list hosil qiling.
  
arr = [1, 2, 3, 2, 4, 1, 5]

nw = []

for i in arr:
    if i not in nw:
        nw.append(i)

print(nw)
# ### **13. 6000 dan keyin 7000 ni qo'shish**

# **Masala sharti:**

# Berilgan ichma-ich listda, `6000` sonidan keyin `7000` sonini qo'shing.

arr = [[1000, 2000], [6000, 8000], [9000]]

for i in arr:
    if 6000 in i:
        i.insert(i.index(6000) + 1, 7000)

print(arr)
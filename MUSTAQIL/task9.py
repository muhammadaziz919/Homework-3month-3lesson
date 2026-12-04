# ### 9. Masala: Sonlar Listidan Juft Sonlarni Ajratish

# **Shart:** Berilgan listdagi faqat juft sonlarni ajratib, yangi list hosil qiling.


arr = [1, 2, 3, 4, 5, 6, 7, 8]

new = []

for i in arr:
    if i % 2 == 0:
        new.append(i)

print(new)
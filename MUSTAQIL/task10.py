# ### 10. Masala: Tupledagi Toq Sonlarni Ajratish

# **Shart:** Tupledagi faqat toq sonlarni ajratib, yangi tuple hosil qiling.

arr = (1, 2, 3, 4, 5, 6, 7)

new = ()

for i in arr:
    if i % 2 == 1:
        new += (i,)

print(new)
# ### 11. Masala: Tupledan Faqat Butun Sonlarni Ajratish

# **Shart:** Tuple ichidan faqat butun sonlarni ajratib, yangi tuple yarating.


arr = (1, "salom", 2.5, 3, "hello", 4)

nev = ()

for i in arr:
    if type(i) == int:
        nev += (i,)

print(nev)
# ### 10. **List Tartibini Aniqlash**

# **Masala Sharti:**

# Berilgan list elementlari o'sish, kamayish yoki tartibsiz tartiblanganligini aniqlang.


arr = [1, 2, 3, 4, 5]

if arr == sorted(arr):
    print("O'sish")
elif arr == sorted(arr, reverse=True):
    print("Kamayish")
else:
    print("Tartibsiz")
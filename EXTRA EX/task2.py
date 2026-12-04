import os
os. system ("cls")


items= [
    (1,2,3),
    (4,5,6),
    (7,8,9)
]

new = []

for i in items:
    new.append((i[-1], i[1], i[0]))


print(new)
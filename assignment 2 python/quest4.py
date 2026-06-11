#duplicate element and their frequency in tuples
t = (1, 2, 3, 2, 4, 5, 1, 2, 3)

for item in set(t):
    if t.count(item) > 1:
        print(item, "appears", t.count(item), "times")
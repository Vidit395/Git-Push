def first_non_repeating(s):
    for ch in s:
        if s.count(ch) == 1:
            return ch
    return None

# print(first_non_repeating("elephant"))
#It will give Output = (l) 

# print(first_non_repeating("swiss"))
# it will give output = (w)

print(first_non_repeating("lol"))
# it will give output = (o)
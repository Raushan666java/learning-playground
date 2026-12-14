# Problem 2 — Valid Anagram (Easy, counts pattern):
s = "rat"
t = "rat"
# True or False? (anagram = same letters, rearranged)

# s2 = "rat"
# t2 = "car"
# # True or False?
# Solve it independently: hint if you want it — "count every letter, compare the two counts." Or brute-force first (sort both), then optimise.
# Post your code + both answers. One at a time — you're on a roll.

def valid_anagram(s,t):
    return sorted(s) == sorted(t)    
print(valid_anagram(s,t))
    
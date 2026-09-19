# # Interview Question (Python round):
# # "Write code that counts how many times each word appears in this sentence, and prints the most common word. No using Python's built-in Counter — write it manually."
# sentence = "the cat sat on the mat and the cat slept"
# # Use the dict as a counter — the pattern:
# counts = {}
# for word in sentence.split():
#     counts[word] = counts.get(word, 0) + 1      # +1 if exists, start at 1 if not
# # Hint: you now know the .get(key, default) trick — that's the whole answer. Fill in ??? and tell me the most common word.
# print(counts)

from collections import defaultdict

words = ["eat", "tea", "bat", "tab", "ate"]
families = defaultdict(list)

# Group words by their sorted key
for word in words:
    sorted_key = "".join(sorted(word))
    families[sorted_key].append(word)

# Print the resulting groups
print(list(families.values()))

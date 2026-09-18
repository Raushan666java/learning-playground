# Interview Question (Python round):
# "Write code that counts how many times each word appears in this sentence, and prints the most common word. No using Python's built-in Counter — write it manually."
sentence = "the cat sat on the mat and the cat slept"
# Use the dict as a counter — the pattern:
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1      # +1 if exists, start at 1 if not
# Hint: you now know the .get(key, default) trick — that's the whole answer. Fill in ??? and tell me the most common word.
print(counts)
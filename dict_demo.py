sentence = "the quick brown fox jumps over the lazy dog the end"
words = sentence.split()
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
print(freq)
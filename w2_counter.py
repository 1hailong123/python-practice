import re
from collections import Counter

text = """
Python is great Python is easy Python is fun
We love Python because Python makes life easy
"""
words = re.findall(r"\w+", text.lower())
counter = Counter(words)
print(counter.most_common(3))

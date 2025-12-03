import string

text = input("Enter a paragraph:\n\n")

text = text.lower()
text = text.translate(str.maketrans("", "", string.punctuation))

words = text.split()
freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print("\nWord Frequency:\n")
for word, count in freq.items():
    print(f"{word} : {count}")

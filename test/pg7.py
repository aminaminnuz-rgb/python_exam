user = input("Enter comma-separated words:\n").split(",")

largest_word = ""
for word in user:
    word = word.strip()   # remove extra spaces
    if len(word) > len(largest_word):
        largest_word = word

print("Largest Word:", largest_word)
print("Lengthiest Word:", len(largest_word))

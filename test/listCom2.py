#1
string = input("Enter a string:\n")

if string.endswith('ing'):
    string += 'ly'
else:
    string += 'ing'

print("Modified String:",string)    



#2

# Input a string
string2 = input("Enter a string:\n").split()

# Find the length of the longest word
max_length = max(len(word) for word in string2)

# List comprehension to get all words with the maximum length
longest_words = [word for word in string2 if len(word) == max_length]

# Display the results
print("Longest word(s):", longest_words)
print("Length of longest word:", max_length)

# Print BINGO if more than one word has the maximum length
if len(longest_words) > 1:
    print("BINGO")

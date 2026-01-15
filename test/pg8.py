
#write a program to a.) determine frequency of alphates in a word

word = input("Enter a string of word:\n")
freq ={}

for char in word:
    if char.isalpha():
        char = char.lower()

        if char in freq:
            freq[char] += 1

        else:
            freq[char] = 1

print("Frequency of word")
for char , count in freq.items():
    print(f"{char}: {count}")    

# b)     create a list of first name and count the no of names that start with a 

# Input: comma-separated first names
names_input = input("Enter first names (comma-separated): ")

# Create a list of names and remove extra spaces
names = [name.strip() for name in names_input.split(",")]

# Initialize a counter
count_a = 0

# Loop through each name
for name in names:
    if name.lower().startswith('a'):  # case-insensitive check
        count_a += 1

# Display results
print("List of names:", names)
print("Number of names starting with 'A':", count_a)



# c) words in a line of text
line = input("enter a text:\n")
word =[w.strip() for w in line.split()]


print(word)


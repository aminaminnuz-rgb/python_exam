with open("infile.txt", "r") as f:
    longest_line = ""
    
    for line in f:
        if len(line) > len(longest_line):
            longest_line = line

print("Lengthiest line:")
print(longest_line)
print("Length =", len(longest_line))

count = 0
with open("infile.txt", "r") as f:
    for line in f:
        count += 1

print("Number of lines =", count)



file = open("infile.txt", "w")
file.write("HAi I am Amina MInna\n")
file.write("Student Studing in MA college")
file.close()

file = open("infile.txt","a")
file.write("\nI completed my degee at Iahia College")
file.close()


file = open("infile.txt","r")
print(file.readlines())
file.close()

file = open("infile.txt","r")
for line in file:
    print(line,end="")

file.close()    
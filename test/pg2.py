
s1 = input("Enter first string")
s2 = input("Enter second string")

if len(s1) >1 and len(s2)>1:
    modidy1 = s2[1] + s1[2:]
    modidy2 = s1[1] + s2[2:]
    res = modidy1 +" "+ modidy2
    print("Aster swapping",res)
else:
    print("emty or too short string")
    
colrs = input("Enter Some colr separated by comma\n")   
colrs_list = [c.strip() for c in colrs.split(",")] 

print("List of Colors",colrs_list)
print("Alternative Colors",colrs_list[::2])

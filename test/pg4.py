s1 = input("Enter first few numbers")
s2 = input("Enter second few numbers")

ss1 = map(int,s1.split())
ss2 = map(int,s2.split())

sss1 = set(ss1)
sss2 = set(ss2)

print("Equal Length:\t",len(sss1) == len(sss2))

print("Sum :\t",sum(sss1) == sum(sss2))

common = sss1 & sss2
print("Value Occur in Both:\n",common)






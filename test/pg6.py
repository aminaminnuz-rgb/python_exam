list1 = input("Enter elements of list1: ").split()
list2 = input("Enter elements of list2: ").split()

# Exact same lists (same elements, same order)
print("Lists exactly same:", list1 == list2)

# Same elements ignoring order and duplicates
print("Same unique elements:", set(list1) == set(list2))

# Elements only in list1
print("Only in list1:", set(list1) - set(list2))

# Elements only in list2
print("Only in list2:", set(list2) - set(list1))

# Common elements
print("Common elements:", set(list1) & set(list2))

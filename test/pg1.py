s = input("Enter a string:")
if len(s) > 0:
    first = s[0]
    sec = s[1]
    modify = first + s[1:].replace(sec,'$')
    print("Modifies string",modify)

else:
    print("String is empty")    


if len(s) >1:
    m = s[-1] + s[1:] + s[0]
    print("Modifies string",m)

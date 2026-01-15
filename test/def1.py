'''def generate_string(s):
    if len(s) < 2:
        return ""
    
    elif len(s) == 2:
        return s
    
    else:
        return s[:2] + s[-2:]
    

print(generate_string("python"))
print(generate_string("ab"))
print(generate_string("p"))
print(generate_string(""))

#2

percentage = float(input("enter percentage:\n"))

if percentage >= 90:
    print("A+")
elif percentage >= 80:
    print("A")
elif percentage >= 70:
    print("B+")
elif percentage >= 60:
    print("B")    
elif percentage >= 50:
    print("C+")  
elif percentage >= 40:
    print("FAIL")          

# 4 
       
def rever_name(name):
    for char in name[::-1]:  # reverse the string
        print(char, end="")

n = input("Enter full name:\n")
rever_name(n)'''


#5

def concat(digit):
    res = ""
    for d in digit:
        res += d
    return res

user = ['1','2','3']
print(concat(user))    



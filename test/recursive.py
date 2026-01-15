def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
    
print("Factorial:",factorial(5))    

def sum_n(n):
    if n == 0:
        return 0
    else:
        return n + sum_n(n-1)
print(sum_n(5))    

def fibo(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n-1) + fibo(n-2)

print(fibo(6))

def reverse_string(s):
    if len(s) == 0:   # Base case
        return s
    else:
        return reverse_string(s[1:]) + s[0]

string_input = input("Enter a string: ")
print("Reversed string:", reverse_string(string_input))

def sum_of_digits(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sum_of_digits(n // 10)
    
num = int(input("Enter a number:\n"))
print("Sum of digits:", sum_of_digits(num))

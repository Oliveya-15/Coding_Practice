# Sum of digits of a number using recursion
n=int(input("enter the number: "))
def digit(n):
    if n==0:
        return 0
    return n%10 + digit(n//10)
print(digit(n))

"""
Input : enter the number: 123
Output : 6
"""
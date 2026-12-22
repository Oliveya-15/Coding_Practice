# Print 1 to N using recursion 
n=int(input("Enter the range: "))
def num(n):
    if n==0: 
        return # 'return' is used here to stop recursion, not to return a useful answer. 
    num(n-1)   # Calling the function again & again by -1 to print recursively 6-5-4-3-2-1
    print(n)
num(n)

"""
# [print-type recursive function]
def num(n):
    if n==0: 
        return  
    num(n-1)   
    print(n)
num(6)
"""

"""
Input : Enter the range: 6
Output : 123456
"""


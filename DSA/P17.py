# Bubble Sort

l=list(map(int,input("Enter values: ").split()))
for i in range(len(l)-1):
    for j in range(len(l)-1-i):
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
print(l)

"""
Input : 5 3 2 8 1
Output : 1 2 3 5 8
"""
# Selection Sort
n=list(map(int,input("Enter the values: ").split()))
for i in range(len(n)-1):
    m=i
    for j in range(i+1,len(n)):
        if n[m]>n[j]:
            m=j
        n[i],n[m]=n[m],n[i]
print(n)

"""
Input : 5 3 2 8 1
Output : 1 2 3 5 8
"""
        

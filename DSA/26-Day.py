# Problem 6 from Week 1 
# Find all Numbers disappeared in an Array
l=list(map(int,input().split()))
r=[]
for i in range(1,len(l)+1):
    if i not in l:
        r.append(i)
print(r)

"""
Example 1:

Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]
Example 2:

Input: nums = [1,1]
Output: [2]
"""

# Find Greastest Common Divisor of Array
a=min(l)
b=max(l)
while b!=0:
    a,b=b,a%b
print(a)

"""
Example 1:
Input: nums = [2,5,6,9,10]
Output: 2
Explanation:
The smallest number in nums is 2.
The largest number in nums is 10.
The greatest common divisor of 2 and 10 is 2.

Example 2:
Input: nums = [7,5,6,8,3]
Output: 1
Explanation:
The smallest number in nums is 3.
The largest number in nums is 8.
The greatest common divisor of 3 and 8 is 1.

Example 3:
Input: nums = [3,3]
Output: 3
Explanation:
The smallest number in nums is 3.
The largest number in nums is 3.
The greatest common divisor of 3 and 3 is 3.
"""

# Problem 11 from Week 2 
# Contains Duplicate
n=list(map(int,input().split()))
s={}
for i in n:
    if i in s:
        print("True")
        break
    s[i]=True
else:
    print("False")
            
"""
Example 1:
Input: nums = [1,2,3,1]
Output: true
Explanation:
The element 1 occurs at the indices 0 and 3.

Example 2:
Input: nums = [1,2,3,4]
Output: false
Explanation:
All elements are distinct.

Example 3:
Input: nums = [1,1,1,3,3,4,3,2,4,2]
Output: true
"""

# Two Sum - Using HashMap
s1={}
t=9
for i in range(len(n)):
    c=t-n[i]
    if c in s1:
        print(s1[c],i)
        break
    s1[n[i]]=i
else:
    print("False")

"""
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
"""


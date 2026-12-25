# Problem 17 from Week 3 
# Longest Common Prefix

s=input().split()
r=""
f=s[0]
for i in range(len(f)):
    for j in range(1,len(s)):
        if i>=len(s[j]) or f[i]!=s[j][i]:
            print(r)
            exit()
    r+=f[i]
print(r)

"""
Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"

Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
"""

# Length of last word

s1=input("Enter the Sentence: ")
l=len(s1)-1
r1=""
while l>=0 and s1[l]==" ":
    l-=1
for i in range(l,-1,-1):
    if s1[i]==" ":
        break
    r1+=s1[i]
print(len(r1))

"""
Example 1:
Input: s = "Hello World"
Output: 5
Explanation: The last word is "World" with length 5.

Example 2:
Input: s = "   fly me   to   the moon  "
Output: 4
Explanation: The last word is "moon" with length 4.

Example 3:
Input: s = "luffy is still joyboy"
Output: 6
Explanation: The last word is "joyboy" with length 6.
"""

# Problem 24 : week 4
# Print 1 to N using recursion only

def num(n1):
    if n1==0:
        return
    num(n1-1)
    print(n1)
num(10)

"""
Input : 4
Output : 1 2 3 4
"""

# Sum of digits of a number using recursion

def digit(n):
    if n==0:
        return 0
    return n%10+digit(n//10)
print(digit(1234))

"""
Input : 1234
Output : 10
"""
# Valid Parenthesis

class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        
        stack=[]
        p={")":"(","}":"{","]":"["}
        for i in s:
            if i=="(" or i=="{" or i=="[":
                stack.append(i)
            elif i in p:
                if len(stack)==0:
                    return False
                if stack[-1] != p[i]:
                    return False
                
                stack.pop()

        return len(stack)==0"""

        r=[]
        p={")":"(","}":"{","]":"["}
        for i in s:
            if i in "({[":
                r.append(i)
            elif i in ")}]":
                if not r:
                    return False
                if r[-1]!=p[i]:
                    return False
                else:
                    r.pop()
        return len(r)==0

"""
Example 1:
Input: s = "()"
Output: true

Example 2:
Input: s = "()[]{}"
Output: true

Example 3:
Input: s = "(]"
Output: false

Example 4:
Input: s = "([])"
Output: true

Example 5:
Input: s = "([)]"
Output: false
"""

"""
SELF TRIAL :-

s="({})"
p={")":"(", "}":"{","]":"["}
r=[]
for i in s:
    if i in "({[":
        r.append(i)
    if i in ")}]":
        if not r:
            print("False")
        if r[-1]!=p[i]:
            print("False")
        else:
            r.pop()
if len(r)==0:
    print("True")
else:
    print("False")"""



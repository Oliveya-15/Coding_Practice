# Valid Parenthesis

class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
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

        return len(stack)==0
        

"""
s="(}"
for i in s:
    if i=="(" and ")" in s:
        print("T")
    elif i=="{" and "}" in s:
        print("T")
    elif i=="[" and "]" in s:
            print("T")
    elif i==")" or i=="}" or i=="]":
         continue
    else:
         print("F")
"""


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
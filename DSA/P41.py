# Maximum nesting depth of the parenthesis

class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        d,m=0,0
        for i in s:
            if i=="(":
                d+=1
                m=max(m,d)
            elif i==")":
                d-=1
        return m

"""
Example 1:
Input: s = "(1+(2*3)+((8)/4))+1"
Output: 3
Explanation:
Digit 8 is inside of 3 nested parentheses in the string.

Example 2:
Input: s = "(1)+((2))+(((3)))"
Output: 3
Explanation:
Digit 3 is inside of 3 nested parentheses in the string.

Example 3:
Input: s = "()(())((()()))"
Output: 3
"""
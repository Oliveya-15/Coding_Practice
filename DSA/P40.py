# BackSpace String Compare

class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        r,r1=[],[]
        for i in s:
            if i=="#":
                if r:
                    r.pop()
            else:
                r.append(i)
        for j in t:
            if j=="#":
                if r1:
                    r1.pop()
            else:
                r1.append(j)
        return r==r1
          

"""
Example 1:
Input: s = "ab#c", t = "ad#c"
Output: true
Explanation: Both s and t become "ac".

Example 2:
Input: s = "ab##", t = "c#d#"
Output: true
Explanation: Both s and t become "".

Example 3:
Input: s = "a#c", t = "b"
Output: false
Explanation: s becomes "c" while t becomes "b".
"""
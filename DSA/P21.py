# Valid Anagram

class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False

        r = {}
        for i in s:
            if i not in r:
                r[i] = 1
            else:
                r[i] += 1

        for j in t:
            if j not in r:
                return False
            r[j] -= 1

        for k in r:
            if r[k] != 0:
                return False

        return True

"""
Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false
"""

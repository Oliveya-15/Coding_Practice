# Valid Palindrome String

class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        
        c=""
        r=[]
        for i in s:
            if i.isalnum():
                c+=i.lower()
                r.append(c)
        s1=c[::-1]
        if c==s1:
            return True
        return False
        """

        l=0
        r=len(s)-1
        while l<r:
            if not s[l].isalnum():
                l+=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
            if s[l].lower()!=s[r].lower():
                return False
            l+=1
            r-=1
        return True

"""
Example 1:
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

Example 2:
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
"""
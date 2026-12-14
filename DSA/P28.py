# Longest Common Prefix

class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        f=strs[0]
        r=""
        for i in range(len(f)):
            for j in range(1,len(strs)):
                if i>=len(strs[j]) or f[i]!=strs[j][i]:
                    return r
            r+=f[i]
        return r

"""
Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"

Example 2:
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
"""
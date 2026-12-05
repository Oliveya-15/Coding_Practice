# Contains Duplicate

class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        
        for i in nums:
            if nums.count(i)>1:
                return True       
        return False
        """
        s={}
        for i in nums:
            if i in s:
                return True
            s[i]=True
        return False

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
"""
        
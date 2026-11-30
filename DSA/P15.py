# Search Insert Position
class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        b=0
        e=len(nums)-1
        while b<=e:
            m=(b+e)//2
            if nums[m]==target:
                return m
            elif nums[m]<target:
                b=m+1
            else:
                e=m-1
        return b

"""
Input: nums = [1,3,5,6], target = 5
Output: 2
Example 2:

Input: nums = [1,3,5,6], target = 2
Output: 1
Example 3:

Input: nums = [1,3,5,6], target = 7
Output: 4
"""
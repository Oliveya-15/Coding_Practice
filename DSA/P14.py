# Binary Search

class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        # Linear Search
        for i in range(len(nums)):
            if nums[i]==target:
                return i
        return -1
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
        return -1

"""
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4
"""
            
        
# Two Sum using HaspMap

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]

        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
        """
        s={}
        for i in range(len(nums)):
            c=target-nums[i]
            if c in s:
                return [s[c],i]
            s[nums[i]]=i
        return False
                
"""
Input : [2,7,11,15] target : 9
Output : [0,1]
"""
# Peak Index in a mountain array

class Solution(object):
    def peakIndexInMountainArray(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        """r=max(arr)
        return arr.index(r)"""
        l=0
        r=len(arr)-1
        while l<r:
            m=(l+r)//2
            if arr[m]<arr[m+1]:
                l=m+1
            else:
                r=m
        return r

"""
Example 1:

Input: arr = [0,1,0]
Output: 1

Example 2:

Input: arr = [0,2,1,0]
Output: 1

Example 3:

Input: arr = [0,10,5,2]
Output: 1
"""

        
        
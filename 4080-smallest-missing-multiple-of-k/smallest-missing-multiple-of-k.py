class Solution(object):
    def missingMultiple(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        hash_set=set(nums) 
        factor=1 

        while (factor*k) in hash_set:
            factor+=1

        return factor*k
        
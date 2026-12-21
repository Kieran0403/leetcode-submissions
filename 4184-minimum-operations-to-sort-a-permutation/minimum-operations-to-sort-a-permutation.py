class Solution(object):
    def minOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        length=len(nums)
        if length==1 or nums==sorted(nums):
            return 0 
        if length==2:
            return 1 
        
        zero=nums.index(0) #Finds the 0
        
        #Check if nums increasing
        increasing=True
        for i in range(1,length):
            if nums[(zero+i)%length]!=i:
                increasing=False
                break

        moves=float("inf")

        #Check is decreasing
        decreasing=True
        for i in range(1,length):
            if nums[(zero-i)%length]!=i:
                decreasing=False
                break
        
        if increasing:
            moves=min(moves,zero)#How many moves to rotate 0 to start
            moves=min(moves,length-zero+2)#Reverse rotate and reverse

        if decreasing:
            moves=min(moves,length-zero)
            moves=min(moves, zero +2)

        if moves==float("inf"):
            return -1
        return moves   
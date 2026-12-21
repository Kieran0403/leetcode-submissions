class Solution(object):
    def minOperations(self, s):
        """
        :type s: str
        :rtype: int
        """
        #Presorted or invalid
        if s == ''.join(sorted(s)):
            return 0
        if len(s)<1 or len(s)==2:
            return -1

        #Start or end correct
        if s[0]== min(s) or s[-1]==max(s):
            return 1

        #Other cases
        if s[0] == max(s) and s.count(max(s))==1 and s[-1] == min(s) and s.count(min(s)) == 1:
            return 3
        return 2
        
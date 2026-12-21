class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """

        open_counter=0
        result =""
        
        for char in s:
            if char=="(":
                if open_counter>0:
                    result+=char
                open_counter+=1
            else:
                open_counter-=1
                if open_counter>0:
                    result+=char
      

        return result 
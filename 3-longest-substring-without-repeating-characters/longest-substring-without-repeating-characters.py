class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        char_index={}
        left_pointer=0
        max_len=0

        for right_pointer in range(len(s)):
            char=s[right_pointer]
            if char in char_index and char_index[char]>=left_pointer: #If already have that character and  
                left_pointer = char_index[char]+1

            char_index[char]=right_pointer

            max_len=max(max_len,right_pointer-left_pointer+1) #Decicde is new or old max length is bigger
        
        return max_len
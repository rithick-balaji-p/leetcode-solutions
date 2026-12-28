class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        last=len(s)
        if " " in s:
            while not s[last-1].isalpha():
                last-=1
            length=0
            while s[last-1].isalpha():
                length+=1
                last-=1
            return length
        return last
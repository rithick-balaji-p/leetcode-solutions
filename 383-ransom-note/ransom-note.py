class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        freq={}
        for i in ransomNote:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for j in magazine:
            if j in freq and freq[j]>0:
                freq[j]-=1
        for k in freq.values():
            if k>0:
                return False
        return True    

        
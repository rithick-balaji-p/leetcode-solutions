class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for j in t:
            if j in freq:
                if freq[j]>0:
                    freq[j]-=1
                else:
                    return False
            else:
                return False
        return True
            
        
class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefix=strs[0]
        for s in strs:
            if s=="":
                return ""
            for i in range(min(len(s),len(prefix))):
                if s[i]!=prefix[i]:
                    prefix=prefix[0:i]
                    if prefix=="":
                        return prefix
                    break
            else:
                prefix=prefix[0:min(len(s),len(prefix))]                                       
        return prefix






        
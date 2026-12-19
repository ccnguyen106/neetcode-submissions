class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        dct = {}
        for i in range(len(s)):
            dct[s[i]] = dct.get(s[i],0) + 1
        for i in range(len(t)):   
            if t[i] not in dct:
                return False
            else: 
                dct[t[i]] = dct.get(t[i],0) - 1
        
        return all(count == 0 for count in dct.values())
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        char_dict = {}
        for char in s:
            if char not in char_dict:
                char_dict[char] = 1
            else:
                char_dict[char] += 1
        
        for char1 in t:
            if char1 not in char_dict:
                return False
            else:
                char_dict[char1] -= 1

        for key,values in char_dict.items():
            if values != 0:
                return False
        return True
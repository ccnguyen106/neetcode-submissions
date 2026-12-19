class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        output_lst = []
        dct = {}
        
        
        for string in strs:
            array = [0] * 26
            for char in string:
                index = ord(char) - ord('a')
                array[index] += 1
            
            key = tuple(array)
            if key not in dct:
                dct[key] = [string]
            else:
                dct[key].append(string)
        
        return list(dct.values())
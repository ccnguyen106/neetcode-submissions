class Solution:

    def encode(self, strs: List[str]) -> str:
        # want to separate by len() + spacer + str
        # 5.Hello5.World
        output = ''
        for word in strs:
            output += str(len(word)) + '.' + word
        return output

    def decode(self, s: str) -> List[str]:
        # given s = '5.Hello5.World'
        # len 14, 
        # pointer
        output, i = [], 0
        while i < len(s):
            j=i
            while s[j] != '.':
                j += 1
            length = int(s[i:j])
            output.append(s[j + 1: length + j + 1])
            i = j+ length + 1
        return output

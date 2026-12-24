class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for i in range(len(strs)):
            string = ''
            for char in strs[i]:
                string += str(ord(char) - ord('a')) + ','
            output += string + '|'
        return output

        # input: ["Hello","World"]
        # output: "-25,4,11,11,14,|-10,14,17,11,3,|"

    def decode(self, s: str) -> List[str]:
        output = []
        for strings in s.split('|')[:-1]:
            string = ''
            for val in strings.split(','):
                if not val:
                    continue
                letter = chr( int(val) + ord('a'))
                string += letter
            output.append(string)
        return output
        
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            coded_str = str(len(strs[i])) + '#' + strs[i]
            encoded_string += coded_str
        return encoded_string

    def decode(self, s: str) -> List[str]:
        words = []
        i = 0
        print(s)
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
                
            length = int(s[i:j])
            start = j + 1
            words.append(s[start: start + length])
            i = start + length
               
        return words


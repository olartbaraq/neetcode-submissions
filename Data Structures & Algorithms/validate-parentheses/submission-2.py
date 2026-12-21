class Solution:
    def isValid(self, s: str) -> bool:
        brackets = ['(', ')', '{', '}', '[', ']']

        char = []
        for i in range(len(s)):
            if s[i] == '(' or s[i] ==  '{' or s[i] == '[':
                char.append(s[i])
            else:
                if not char:
                    return False
                top_element = char[-1]
                index = brackets.index(top_element)
                closed_char = index + 1
                if s[i] != brackets[closed_char]:
                    return False
                else:
                    char.pop()
        return len(char) == 0
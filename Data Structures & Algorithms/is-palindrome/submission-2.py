class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = s.strip().replace(" ", "").lower()
        filtered_chars = filter(str.isalnum, new_s)
        filtered_s = "".join(filtered_chars)
        return filtered_s == filtered_s[::-1]
        
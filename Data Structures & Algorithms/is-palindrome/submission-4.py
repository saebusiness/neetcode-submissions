class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(char for char in s if char.isalnum())
        forwards = clean.lower().replace(" ","")
        backwards = forwards[::-1]
        return forwards == backwards
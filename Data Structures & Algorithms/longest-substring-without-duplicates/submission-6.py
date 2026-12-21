class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_l = 0
        seen = set()
        l = 0
        for r in range(len(s)):
            if s[r] in seen:
                while s[r] in seen:
                    seen.remove(s[l])
                    l += 1
            seen.add(s[r])
            max_l = max(r - l + 1, max_l)
        return max_l

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_set = set(s)
        max_l = 0

        for char in char_set:
            diff = 0
            l = 0
            for r in range(len(s)):

                if s[r] != char:
                    diff += 1
                    
                    while diff > k and l <= r:
                        if s[l] != char:
                            diff -= 1
                        l += 1
                max_l = max(r - l + 1, max_l)
        
        return max_l                    

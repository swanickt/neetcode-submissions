class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        counts = [0] * 26

        L = 0

        best = 0

        for R, char in enumerate(s):
            
            counts[ord(char) - ord("A")] += 1
            
            total = sum(counts)
            
            while total - max(counts) > k:
                counts[ord(s[L]) - ord("A")] -= 1
                total -= 1
                L+=1
            
            best = max(best, R-L+1)
        
        return best

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        L = 0
        R = 0

        last_seen_char_index = {}
        best = 0

        while R < len(s):
            
            character = s[R]
            last_seen = last_seen_char_index.get(character, -1)

            if last_seen < L:
                best = max(best, R-L+1)
                last_seen_char_index[character] = R
                R += 1
            else:
                L = last_seen + 1

        return best
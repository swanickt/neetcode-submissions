class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for string in strs:
            signature = [0] * 26
            
            for char in string:
                signature[ord(char) - ord('a')] += 1
            
            tuple_signature = tuple(signature)
            if tuple_signature in groups:
                groups[tuple_signature].append(string)
            else:
                groups[tuple_signature] = [string]
        
        return [group for group in groups.values()]

                
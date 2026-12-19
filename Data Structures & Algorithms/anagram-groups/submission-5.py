class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for string in strs:
            chars = [0] * 26
            for char in string:
                chars[ord(char) - ord("a")] += 1
            
            immchars = tuple(chars)
            if immchars not in anagrams:
                anagrams.update({immchars: [string]})
            else:
                (anagrams[immchars]).append(string)
        return list(anagrams.values())
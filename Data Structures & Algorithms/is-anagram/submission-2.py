class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        for char in s:
            if char not in dicts:
                dicts.update({char: 1})
            else:
                dicts[char] += 1
        dictt = {}
        for char in t:
            if char not in dictt:
                dictt.update({char: 1})
            else:
                dictt[char] += 1

        if dicts == dictt:
            return True
        return False
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            encoded_string += str(len(list(strs[i]))) + "!" + strs[i]
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "!":
                j += 1
            count = int(s[i:j])
            i = j + 1
            j = i + count
            decoded_string.append(s[i:j])
            i = j

        return decoded_string
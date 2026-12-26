class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        pre = 0
        suf = len(s) - 1

        while (pre < suf):
            if not ((ord("a") <= ord(s[pre]) <= ord("z")) or (ord("0") <= ord(s[pre]) <= ord("9"))):
                pre += 1
                continue
            
            if not ((ord("a") <= ord(s[suf]) <= ord("z")) or (ord("0") <= ord(s[suf]) <= ord("9"))):
                suf -= 1
                continue

            if s[pre] != s[suf]:
                return False
                
            pre += 1
            suf -= 1
        
        return True
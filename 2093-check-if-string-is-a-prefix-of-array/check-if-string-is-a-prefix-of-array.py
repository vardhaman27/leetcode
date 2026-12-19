class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        comb = ""
        for i in words:
            comb += i
            if comb == s:
                return True
        return False

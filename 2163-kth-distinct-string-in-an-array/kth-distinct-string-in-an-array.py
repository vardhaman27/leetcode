class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        s ={}
        for i in arr:
            s[i] = s.get(i,0)+1
        a = 0
        for num, count in s.items():
            if count == 1:
                a+=1
            if k==a:
                return num
        return ""
        
        

        
        
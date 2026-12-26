class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = {}
        count_t = {}
        
        for n in s:
            count_s[n] = count_s.get(n,0) + 1
        
        for n in t:
            count_t[n] = count_t.get(n,0) + 1
        
        if count_s == count_t:
            return True
        else:
            return False
        


        

        
    
        
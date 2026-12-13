class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
    
        s1Count = {}
        for char in s1:
            s1Count[char] = s1Count.get(char, 0) + 1
                
        s2Count = {}
        l, r = 0, 0
        s2Count[s2[r]] = 1
        
        while r + 1 <= len(s2):
            if s1Count == s2Count:
                return True
            
            if r - l + 1 == len(s1):
                s2Count[s2[l]] -= 1
                if s2Count[s2[l]] == 0:
                    s2Count.pop(s2[l])
                l += 1
                
            r += 1
            if r < len(s2):
                s2Count[s2[r]] = s2Count.get(s2[r], 0) + 1
        
        return False
                


            

        
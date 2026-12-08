
# moey money
# monkey money
# mopey money

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = {}
        def search(i, j):
            if i >= len(word1):
                return len(word2) - j
            
            if j >= len(word2):
                return len(word1) - i
            
            if (i, j) in dp:
                return dp[(i, j)] 
            
            if word1[i] != word2[j]:
                insert = 1 + search(i, j+1) # add one but move both
                remove = 1 + search(i+1, j) # add one but move word1 only
                replace = 1 + search(i+1, j+1) # add one but move word2 only
                dp[(i, j)] = min(insert, remove, replace)
            else:
                dp[(i, j)] = search(i+1, j+1)
            
            return dp[(i, j)]
        
        return search(0, 0)

            
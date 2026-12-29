class Solution(object):
    def mergeAlternately(self, word1, word2):
        merged = []
        m, n = len(word1), len(word2)

        for i in range(max(m,n)):
            if i<m:
                merged.append(word1[i])
            if i<n:
                merged.append(word2[i])
        
        return "".join(merged)

        
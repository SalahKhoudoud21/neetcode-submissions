class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Manacher's algorithm
        
        t = '#' + '#'.join(s) + '#'
        n = len(t)
        p = [0] * n
        c = 0
        r = 0
        max_len = 0
        max_cen = 0
        for i in range(n):
            if i < r:
                mirror = 2*c - i
                p[i] = min(p[mirror], r - i)
            
            le = i - p[i] - 1
            ri = i + p[i] + 1

            while le >= 0 and ri < n and t[le] == t[ri]:
                p[i] += 1
                le -= 1
                ri += 1
            
            if i + p[i] > r:
                r = i + p[i]
                c = i
            
            if p[i] > max_len:
                max_len = p[i]
                max_cen = i
        
        start = (max_cen - max_len)//2
        return s[start:start+max_len]
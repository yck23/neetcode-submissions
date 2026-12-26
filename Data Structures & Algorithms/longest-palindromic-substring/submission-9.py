class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n<2:
            return s[0]
        longestpal = s[0]
        for i in range(n-1):
            j=i+1
            while j<n and i>=0:
                if s[i]==s[j]:
                    if j-i>=len(longestpal):
                        longestpal=s[i:j+1]
                    i-=1
                    j+=1
                else:
                    break
        for pos in range(1, n-1):
            i=pos-1
            j=pos+1
            while j<n and i>=0:
                if s[i]==s[j]:
                    if j-i>=len(longestpal):
                        longestpal=s[i:j+1]
                    i-=1
                    j+=1
                else:
                    break
        return longestpal

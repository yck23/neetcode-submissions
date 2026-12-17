class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        n = len(s)
        maxfreq = 0
        freqdict = {}
        maxstrlen = 0
        for right in range(n):
            letter = s[right]
            freqdict[letter] = freqdict.get(letter, 0) + 1
            maxfreq = max(maxfreq, freqdict[letter])
            if right-left-maxfreq+1 > k:
                freqdict[s[left]] -= 1
                left+=1
            maxstrlen = max(maxstrlen, right-left+1)
        return maxstrlen
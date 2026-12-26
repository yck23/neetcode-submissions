class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1dict = {}
        for letter in s1:
            if letter in s1dict:
                s1dict[letter] += 1
            else:
                s1dict[letter] = 1
        n = len(s1)
        i, j = 0, n
        
        s2dict = {}
        for letter in s2[:n]:
            if letter in s2dict:
                s2dict[letter] += 1
            else:
                s2dict[letter] = 1
        if s1dict==s2dict:
                return True
        while j<len(s2):
            if s2[j] in s2dict:
                s2dict[s2[j]] += 1
            else:
                s2dict[s2[j]] = 1
            s2dict[s2[i]] -= 1
            if s2dict[s2[i]] == 0:
                s2dict.pop(s2[i])
            if s1dict==s2dict:
                return True
            i += 1
            j += 1
        return False
            
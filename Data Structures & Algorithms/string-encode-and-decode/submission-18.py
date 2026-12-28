class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for word in strs:
            res += str(len(word))+"#"+word
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i=0
        number = ""
        while i<len(s):
            # print(res)
            if not number:
                number = s[i]
                i+=1
                continue
            if number and s[i] == '#':
                res.append(s[i+1:i+int(number)+1])
                i += int(number)+1
                # print(number)
                number = ""
                continue
            if number and s[i] != '#':
                # print(number, s[i])
                number += s[i]
                i+=1
                continue
        return res



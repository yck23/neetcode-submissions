class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0, 1]

        while len(output) <= n:
            for i in range(len(output)):
                output.append(1+output[i])
        return output[:n+1]


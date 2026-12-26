class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
            
        output = [0, 1]
        
        # Double the array until it's large enough, then slice it
        while len(output) <= n:
            output.extend([x + 1 for x in output])
            
        return output[:n + 1]
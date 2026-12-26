class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
            
        output = [0, 1]
        
        while len(output) <= n:
            current_len = len(output)
            for i in range(current_len):
                output.append(1 + output[i])
                
                # Early stop as soon as we reach the required length
                if len(output) > n:
                    break
                    
        return output[:n + 1]
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, tem in enumerate(temperatures):
            
            
            # print(stack, res)

            # if not stack:
            #     stack.append([i, tem])
            #     continue

            while stack:
                if tem > stack[-1][1]:
                    res[stack[-1][0]] = i - stack[-1][0]
                    stack.pop()
   
                else: 
                    break
            stack.append([i, tem])
        return res

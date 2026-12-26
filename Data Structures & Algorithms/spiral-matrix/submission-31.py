class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return []
            
        m = len(matrix)
        n = len(matrix[0])
        top, bottom = 0, m-1
        left, right = 0, n-1
        output = []
        
        while top <= bottom and left <= right:
            
            # 1. Top row
            for i in range(left, right+1):
                output.append(matrix[top][i])
            top += 1

            # 2. Right column
            for i in range(top, bottom+1):
                output.append(matrix[i][right])
            right -= 1
            
            # 3. Bottom row (guard against single-row matrices)
            if top <= bottom:
                for i in range(right, left-1, -1):
                    output.append(matrix[bottom][i])
                bottom -= 1
                
            # 4. Left column (guard against single-column matrices)
            if left <= right:
                for i in range(bottom, top-1, -1):
                    output.append(matrix[i][left])
                left += 1
                
        return output
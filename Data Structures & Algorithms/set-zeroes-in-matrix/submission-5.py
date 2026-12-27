class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = len(matrix)
        cols = len(matrix[0])
        
        # Flag to check if the first column needs to be set to zero
        is_col = False
        
        for i in range(rows):
            if matrix[i][0] == 0:
                is_col = True
            for j in range(1, cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
                    
        # Iterate and mark cells using first row/col as markers
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
                    
        # Process the first row
        if matrix[0][0] == 0:
            for j in range(cols):
                matrix[0][j] = 0
                
        # Process the first column
        if is_col:
            for i in range(rows):
                matrix[i][0] = 0
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zeroarr = []
        for i, row in enumerate(matrix):
            for j, ele in enumerate(row):
                if ele == 0:
                    zeroarr.append([i, j])
        for zerolabel in zeroarr:
            i, j = zerolabel
            matrix[i] = [0]*len(matrix[i])
            for k in range(len(matrix)):
                matrix[k][j] = 0
        



        
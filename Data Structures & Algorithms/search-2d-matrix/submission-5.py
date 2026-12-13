class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        left = [0,0]
        right = [m-1, n-1]
        if matrix[left[0]][left[1]] == target:
            return True
        if matrix[right[0]][right[1]] == target:
            return True
        while target>matrix[left[0]][left[1]] and target<matrix[right[0]][right[1]]:
            lefttot = left[0]*n + left[1]
            righttot = right[0]*n + right[1]
            midtot = (lefttot + righttot)//2
            mid = [midtot//n, midtot%n]
            # print(left, mid, right)
            if mid == left or mid == right:
                return False
            if matrix[mid[0]][mid[1]] == target:
                return True
            if matrix[mid[0]][mid[1]] > target:
                right = mid[:]
            if matrix[mid[0]][mid[1]] < target:
                left = mid[:]

        return False
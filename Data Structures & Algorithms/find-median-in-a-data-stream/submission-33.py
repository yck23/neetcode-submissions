class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        n=len(self.arr)
        if n==0:
            self.arr = [num]
            return
        left = 0
        right = n
        while left<right:
            mid = (left+right)//2
            if num>self.arr[mid]:
                left = mid+1
            else:
                right = mid
        self.arr.insert(left, num)


    def findMedian(self) -> float:
        n = len(self.arr)
        if n%2 == 1:
            return self.arr[(n-1)//2]
        else:
            return float(self.arr[(n-1)//2]+self.arr[(n)//2])/2
        
        
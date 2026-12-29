class Solution:
    def myPow(self, x: float, n: int) -> float:
        b=1
        l=0
        while abs(n)>=b:
            b = b<<1
            l+=1
            # print(b,l)
        arrx = x
        res=1
        # print(arr)
        for i in range(l):
            if (abs(n)>>i) & 1:
                res *= arrx

                # print((l>>i) & 1, arr[i], res)
            arrx= arrx*arrx
        if n>0: 
            return res
        else:
            return 1/res
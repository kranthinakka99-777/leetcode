class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        e=n*(n+1)
        o=n*n
        for i in range(n,0,-1):
            if o%i==0 and e%i==0:
                 return i

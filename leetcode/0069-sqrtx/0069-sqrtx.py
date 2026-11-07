class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x//2+1
        ans = 0
        while low <= high:
            middle = (low+high)//2

            if middle*middle == x:
                return middle
            elif middle*middle > x:
                high = middle-1
                ans = middle
            else:
                low = middle +1
        
        return ans-1
        
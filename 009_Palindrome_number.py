class Solution:
    def isPalindrome(self, x: int) -> bool:
        z=x
        y=0
        if z<0:
            return False
        while z!=0:
            y=y*10+(z%10)
            z=z//10
        return x==y 
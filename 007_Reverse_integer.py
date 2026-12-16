class Solution:
    def reverse(self, x: int) -> int:
        rev=False
        if x<abs(x):
            x=abs(x)
            rev=True
        y=0
        while x!=0:
            next_num=(x%10)
            if (((2**31)-1)//10)==y :#is equal to max value
                if rev and next_num<=8:#if yes and negitive check last 
                    y=y*10+(next_num)
                    return y*-1
                elif rev==False and next_num<=7:# if yes and positive check last value
                    y=y*10+(next_num)
                    return y
                else:
                    return 0
            elif (((2**31)-1)//10)>y :#if less then it 
                y=y*10+(next_num)
                x=x//10
            else:
                return 0

        if rev==True and y*-1>=-1*(2**31):
            return y*-1
        elif rev==False and y<=((2**31)-1):
            return y
        else:
            return 0
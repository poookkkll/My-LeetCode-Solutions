class Solution:
    def myAtoi(self, s: str) -> int:
        x=0
        s=s.strip()
        positive=True
        if not s:
            return 0
        if "-"== s[0]:
            positive=False
            s=s.replace("-","",1)
        elif "+" == s[0]:
            s=s.replace("+","",1)
        for i in range(len(s)):
            try:
                x=x*10+(int(s[i]))
            except ValueError:
                break
        if positive==False:
            x=-x    
        if x<0 and x < -1*(2**31):
            return -1*(2**31)
        elif x>0 and x> (2**31)-1:
            return (2**31)-1
        else:
            return x
